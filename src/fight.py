import math
from dataclasses import dataclass
from typing import Type, Optional

from src.base import (
    Kinded,
    Troop,
    TroopKind,
    Skill,
    SkillSet,
    Army,
    DamageStage,
    BaseStats,
)
from src.hero import Hero


@dataclass
class TroopsTruePower:
    damage: float
    absorption: float


def calc_troops_true_power(
    units: dict[Troop, int],
    base_stats: BaseStats,
    hero_stats: Optional[BaseStats] = None,
) -> TroopsTruePower:
    """
    Calculates true stats for a single troop type (e.g., infantry) by summing
    and multiplying all stats of all units (e.g., inf t9, t10, t10 fc3)
    """
    if not hero_stats:
        hero_stats = BaseStats()

    base_attack = 1 + (base_stats.attack_pct + hero_stats.attack_pct) / 100
    base_defense = 1 + (base_stats.defense_pct + hero_stats.defense_pct) / 100
    base_lethality = 1 + (base_stats.lethality_pct + hero_stats.lethality_pct) / 100
    base_health = 1 + (base_stats.health_pct + hero_stats.health_pct) / 100

    total_dmg = 0
    total_absorb = 0

    dmg_by_unit: dict[Troop, tuple[float, float]] = {}
    absorb_by_unit: dict[Troop, tuple[float, float]] = {}

    non_zero = False

    for unit, count in units.items():
        if count <= 0:
            continue

        non_zero = True

        attack = unit.attack * base_attack
        defense = unit.defense * base_defense
        lethality = unit.lethality * base_lethality
        health = unit.health * base_health

        unit_dmg = attack * lethality / 100
        unit_absorb = defense * health / 100

        weighted_dmg = unit_dmg * count
        weighted_absorb = unit_absorb * count

        total_dmg += weighted_dmg
        total_absorb += weighted_absorb

        dmg_by_unit[unit] = (unit_dmg, weighted_dmg)
        absorb_by_unit[unit] = (unit_absorb, weighted_absorb)

    if non_zero:
        true_dmg = 1
        for _, (unit_dmg, weighted_dmg) in dmg_by_unit.items():
            true_dmg *= unit_dmg ** (weighted_dmg / total_dmg)

        true_absorb = 1
        for _, (unit_absorb, weighted_absorb) in absorb_by_unit.items():
            true_absorb *= unit_absorb ** (weighted_absorb / total_absorb)
    else:
        true_dmg = 0
        true_absorb = 0

    # print("total atk", total_dmg)
    # print("true dmg", true_dmg)
    # print("")
    return TroopsTruePower(damage=true_dmg, absorption=true_absorb)


class Fighter:
    # immutable
    army: Army
    bonus_score: Kinded[BaseStats]
    power: Kinded[TroopsTruePower]
    heroes: tuple[Optional[Hero], Optional[Hero], Optional[Hero]]
    skills: SkillSet

    # mutable
    dead: Kinded[int]

    def __init__(
        self,
        army: Army,
        bonus_score: Kinded[BaseStats],
        heroes: Optional[tuple[Optional[Hero], Optional[Hero], Optional[Hero]]] = None,
        joiners: Optional[
            tuple[Optional[Hero], Optional[Hero], Optional[Hero], Optional[Hero]]
        ] = None,
    ):
        self.army = army
        self.bonus_score = bonus_score

        if not heroes:
            heroes: tuple[Optional[Hero], Optional[Hero], Optional[Hero]] = (
                None,
                None,
                None,
            )

        if not joiners:
            joiners = (None, None, None, None)

        self.power = Kinded[TroopsTruePower](
            infantry=calc_troops_true_power(
                units=army.infantry,
                base_stats=bonus_score.infantry,
                hero_stats=heroes[0].stats if heroes[0] else None,
            ),
            lancers=calc_troops_true_power(
                units=army.lancers,
                base_stats=bonus_score.lancers,
                hero_stats=heroes[1].stats if heroes[1] else None,
            ),
            marksmen=calc_troops_true_power(
                units=army.marksmen,
                base_stats=bonus_score.marksmen,
                hero_stats=heroes[2].stats if heroes[2] else None,
            ),
        )

        # Add all unique skills of troops
        # Gotcha: original simulator would run Ambusher for all lancers even if
        # there was only a single t7+ lancer, no idea if that's the case, but we
        # leave it as is
        skill_types: set[Type[Skill]] = set()
        for unit in army.infantry.keys():
            skill_types.update(unit.skills)

        for unit in army.lancers.keys():
            skill_types.update(unit.skills)

        for unit in army.marksmen.keys():
            skill_types.update(unit.skills)

        skills = [it() for it in skill_types]
        for hero in heroes:
            if hero:
                skills.extend(hero.skills)

        self.skills = SkillSet(skills)

        self.dead = Kinded[int](infantry=0, lancers=0, marksmen=0)

    def kind_left(self, kind: TroopKind) -> float:
        return self.army.kind_count(kind) - self.dead[kind]

    def infantry_left(self) -> float:
        return max(self.kind_left(TroopKind.INFANTRY), 0)

    def lancers_left(self) -> float:
        return max(self.kind_left(TroopKind.LANCERS), 0)

    def marksmen_left(self) -> float:
        return max(self.kind_left(TroopKind.MARKSMEN), 0)

    def kinded_left(self) -> Kinded[int]:
        return Kinded[int](
            infantry=self.infantry_left(),
            lancers=self.lancers_left(),
            marksmen=self.marksmen_left(),
        )

    def total_left(self) -> float:
        return self.infantry_left() + self.lancers_left() + self.marksmen_left()

    def frontline(self) -> TroopKind:
        if self.infantry_left() > 0:
            return TroopKind.INFANTRY
        elif self.lancers_left() > 0:
            return TroopKind.LANCERS
        elif self.marksmen_left() > 0:
            return TroopKind.MARKSMEN

        raise ValueError("oopsie woopsie")

    def troops_str(self) -> str:
        return "/".join(
            [
                f"{self.infantry_left():.2f}",
                f"{self.lancers_left():.2f}",
                f"{self.marksmen_left():.2f}",
            ]
        )


def calculate_skill_kills(
    round_index: int,
    kind: TroopKind,
    target: TroopKind,
    attacker_skills: SkillSet,
    defender_skills: SkillSet,
    base_kills: float,
) -> float:
    def get_dmg_mul(stage: DamageStage) -> float:
        return attacker_skills.get_mul(
            round_index=round_index,
            stage=stage,
            attacker=kind,
            defender=target,
        )

    def get_def_mul(stage: DamageStage) -> float:
        return defender_skills.get_mul(
            round_index=round_index,
            stage=stage,
            attacker=kind,
            defender=target,
        )

    # Troops skills e.g. mm increased damage to inf
    troop_dmg_mul = get_dmg_mul(DamageStage.TROOP_DAMAGE)
    troop_def_mul = get_def_mul(DamageStage.TROOP_DEFENSE)
    troop_kills = base_kills * troop_dmg_mul / troop_def_mul
    print(
        "troop kills",
        troop_kills,
        "dmg",
        troop_dmg_mul,
        "def",
        troop_def_mul,
    )

    # After here is the most convenient place to calculate bear damage with
    # skill activations

    # Seo/Sergey
    attack_mul = get_dmg_mul(DamageStage.ATTACK_UP)
    defense_mul = get_def_mul(DamageStage.ATTACK_DOWN)
    attack_kills = troop_kills * attack_mul / defense_mul
    print(
        "atk kills",
        attack_kills,
        "dmg",
        attack_mul,
        "def",
        defense_mul,
    )

    # Jessie/Jasser/Patrick
    leth_mul = get_dmg_mul(DamageStage.LETHALITY)
    health_mul = get_def_mul(DamageStage.HEALTH)
    base_leth_kills = attack_kills * leth_mul / health_mul
    print(
        "leth kills",
        base_leth_kills,
        "dmg",
        leth_mul,
        "def",
        health_mul,
    )

    # Sonya
    dmg_dealt_up_mul = get_dmg_mul(DamageStage.DAMAGE_DEALT_UP)
    dmg_dealt_down_mul = get_def_mul(DamageStage.DAMAGE_DEALT_DOWN)
    dmg_dealt_kills = base_leth_kills * dmg_dealt_up_mul / dmg_dealt_down_mul
    print(
        "dmg dealt kills",
        dmg_dealt_kills,
        "dmg",
        dmg_dealt_up_mul,
        "def",
        dmg_dealt_down_mul,
    )

    dmg_taken_up_mul = get_dmg_mul(DamageStage.DAMAGE_TAKEN_UP)
    dmg_taken_down_mul = get_def_mul(DamageStage.DAMAGE_TAKEN_DOWN)
    dmg_taken_kills = dmg_dealt_kills * dmg_taken_up_mul / dmg_taken_down_mul
    print(
        "dmg taken kills",
        dmg_taken_kills,
        "dmg",
        dmg_taken_up_mul,
        "def",
        dmg_taken_down_mul,
    )

    # Now we separate into two branches: normal damage and skill damage

    # Normal damage multipliers
    normal_dmg_mul = get_dmg_mul(DamageStage.NORMAL_DAMAGE_UP)
    normal_def_mul = get_def_mul(DamageStage.NORMAL_DAMAGE_DOWN)
    normal_dmg_kills = dmg_taken_kills * normal_dmg_mul / normal_def_mul
    print(
        "normal dmg kills",
        normal_dmg_kills,
        "dmg",
        normal_dmg_mul,
        "def",
        normal_def_mul,
    )

    def get_skill_kills(stage: DamageStage, coef: float) -> float:
        return attacker_skills.get_skill_kills(
            round_index=round_index,
            stage=stage,
            attacker=kind,
            defender=target,
            base_kills=dmg_taken_kills,
            coef=coef,
        )

    # Compute skill damage multipliers
    skill_dmg_mul = get_dmg_mul(DamageStage.SKILL_DAMAGE_UP)
    skill_def_mul = get_def_mul(DamageStage.SKILL_DAMAGE_DOWN)
    skill_dmg_coef = skill_dmg_mul / skill_def_mul

    skill_kills = get_skill_kills(
        stage=DamageStage.SKILL_DAMAGE,
        coef=skill_dmg_coef,
    )
    # 2M base
    # 10% Reina -> 2.2M normal damage
    # 20% strike from some random Skill = 2M * 0.2 = 40k kills
    # Wu

    total_damage_kills = normal_dmg_kills + skill_kills

    extra_dmg_mul = get_dmg_mul(DamageStage.EXTRA_DAMAGE_UP)
    extra_def_mul = get_def_mul(DamageStage.EXTRA_DAMAGE_DOWN)
    extra_dmg_coef = extra_dmg_mul / extra_def_mul

    extra_kills = get_skill_kills(
        stage=DamageStage.EXTRA_DAMAGE,
        coef=extra_dmg_coef,
    )

    final_kills = total_damage_kills + extra_kills
    return final_kills


def calculate_attack_kills(
    round_index: int,
    kind: TroopKind,
    attacker: Fighter,
    defender: Fighter,
    min_army_troops: int,
) -> Kinded[int]:
    result = Kinded[int](infantry=0, lancers=0, marksmen=0)

    attacking_troops = attacker.kind_left(kind)
    if attacking_troops <= 0:
        return result

    if defender.skills.is_stunned(round_index=round_index, kind=kind):
        return result

    effective_count = math.ceil((attacking_troops**0.5) * (min_army_troops**0.5))

    target: Optional[TroopKind] = attacker.skills.get_preferred_target(kind)
    if not target or defender.army.kind_count(target) <= 0:
        target: TroopKind = defender.frontline()

    # How would I converge the ambusher?
    # E.g. ambusher gives 20% chance to strike marksmen
    # so 20% of effective count goes to mm if present, 80% to frontline

    print(kind, "->", target)

    damage = attacker.power[kind].damage
    absorb = defender.power[target].absorption
    base_kills = effective_count * damage / absorb / 100

    print(
        "\teffective count",
        effective_count,
        "dmg",
        damage,
        "absorb",
        absorb,
        "kills",
        base_kills,
    )

    skill_kills = calculate_skill_kills(
        round_index=round_index,
        kind=kind,
        target=target,
        attacker_skills=attacker.skills,
        defender_skills=defender.skills,
        base_kills=base_kills,
    )

    result[target] += skill_kills
    return result
