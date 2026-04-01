from dataclasses import dataclass, replace
from typing import Optional, Type, Literal

from src.base import BaseStats, Kinded, TroopKind, StatMultipliers, WidgetBuff
from src.hero import Hero, SSRHero
from src.skills import SkillSet, Skill
from src.troops import Troop


@dataclass
class TroopsTruePower:
    damage: float
    absorption: float


def calc_troops_true_power(
    units: dict[Troop, int],
    base_stats: BaseStats,
) -> TroopsTruePower:
    """
    Calculates true stats for a single troop type (e.g., infantry) by summing
    and multiplying all stats of all units (e.g., inf t9, t10, t10 fc3)
    """

    base_attack = 1 + base_stats.attack_pct / 100
    base_defense = 1 + base_stats.defense_pct / 100
    base_lethality = 1 + base_stats.lethality_pct / 100
    base_health = 1 + base_stats.health_pct / 100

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

    return TroopsTruePower(damage=true_dmg, absorption=true_absorb)


class Army(Kinded[dict[Troop, int]]):
    def kind_count(self, kind: TroopKind):
        return sum(self[kind].values())

    def infantry_count(self) -> int:
        return self.kind_count(TroopKind.INFANTRY)

    def lancers_count(self) -> int:
        return self.kind_count(TroopKind.LANCERS)

    def marksmen_count(self):
        return self.kind_count(TroopKind.MARKSMEN)

    def troop_count(self) -> int:
        return self.infantry_count() + self.lancers_count() + self.marksmen_count()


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

        self.heroes = heroes

        if not joiners:
            joiners = (None, None, None, None)

        self.power = Kinded[TroopsTruePower](
            infantry=calc_troops_true_power(
                units=army.infantry,
                base_stats=bonus_score.infantry,
            ),
            lancers=calc_troops_true_power(
                units=army.lancers,
                base_stats=bonus_score.lancers,
            ),
            marksmen=calc_troops_true_power(
                units=army.marksmen,
                base_stats=bonus_score.marksmen,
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

        for hero in joiners:
            if hero:
                skills.append(hero.skills[0])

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

    @staticmethod
    def create_from(
        mode: Literal["solo", "rally", "garrison"],
        army: Army,
        base_stats: Kinded[BaseStats],
        heroes: Optional[tuple[Optional[Hero], Optional[Hero], Optional[Hero]]] = None,
        joiners: Optional[
            tuple[Optional[Hero], Optional[Hero], Optional[Hero], Optional[Hero]]
        ] = None,
        pet_buffs: StatMultipliers = StatMultipliers(),
        pet_debuffs: StatMultipliers = StatMultipliers(),
        city_buffs: StatMultipliers = StatMultipliers(),
        city_debuffs: StatMultipliers = StatMultipliers(),
    ):
        # Make a copy of base_stats so we don't mutate the original object
        bonus_score = Kinded[BaseStats](
            infantry=replace(base_stats.infantry),
            lancers=replace(base_stats.lancers),
            marksmen=replace(base_stats.marksmen),
        )

        if not heroes:
            heroes: tuple[Optional[Hero], Optional[Hero], Optional[Hero]] = (
                None,
                None,
                None,
            )

        for hero in heroes:
            if not hero:
                continue

            bonus_score[hero.kind].attack_pct += hero.stats.attack_pct
            bonus_score[hero.kind].defense_pct += hero.stats.defense_pct

        for kind in TroopKind:
            bonus_score[kind].attack_pct *= (
                pet_buffs.attack_mul / pet_debuffs.attack_mul
            )
            bonus_score[kind].defense_pct *= (
                pet_buffs.defense_mul / pet_debuffs.defense_mul
            )
            bonus_score[kind].lethality_pct *= (
                pet_buffs.lethality_mul / pet_debuffs.lethality_mul
            )
            bonus_score[kind].health_pct *= (
                pet_buffs.health_mul / pet_debuffs.health_mul
            )

        for kind in TroopKind:
            bonus_score[kind].attack_pct *= (
                city_buffs.attack_mul / city_debuffs.attack_mul
            )
            bonus_score[kind].defense_pct *= (
                city_buffs.defense_mul / city_debuffs.defense_mul
            )
            bonus_score[kind].lethality_pct *= (
                city_buffs.lethality_mul / city_debuffs.lethality_mul
            )
            bonus_score[kind].health_pct *= (
                city_buffs.health_mul / city_debuffs.health_mul
            )

        mul_map = {
            0: 0.00,
            1: 0.05,
            2: 0.075,
            3: 0.10,
            4: 0.125,
            5: 0.15,
        }

        for hero in heroes:
            if isinstance(hero, SSRHero):
                buff = hero.widget_buff()
                mul = 1 + mul_map[hero.widget_lvl // 2]

                if mode == "rally":
                    if buff == WidgetBuff.RALLY_ATTACK:
                        for kind in TroopKind:
                            bonus_score[kind].attack_pct *= mul

                    if buff == WidgetBuff.RALLY_DEFENSE:
                        for kind in TroopKind:
                            bonus_score[kind].defense_pct *= mul

                    if buff == WidgetBuff.RALLY_LETHALITY:
                        for kind in TroopKind:
                            bonus_score[kind].lethality_pct *= mul

                    if buff == WidgetBuff.RALLY_HEALTH:
                        for kind in TroopKind:
                            bonus_score[kind].health_pct *= mul

                if mode == "garrison":
                    if buff == WidgetBuff.GARRISON_ATTACK:
                        for kind in TroopKind:
                            bonus_score[kind].attack_pct *= mul

                    if buff == WidgetBuff.GARRISON_DEFENSE:
                        for kind in TroopKind:
                            bonus_score[kind].defense_pct *= mul

                    if buff == WidgetBuff.GARRISON_LETHALITY:
                        for kind in TroopKind:
                            bonus_score[kind].lethality_pct *= mul

                    if buff == WidgetBuff.GARRISON_HEALTH:
                        for kind in TroopKind:
                            bonus_score[kind].health_pct *= mul

        return Fighter(
            army=army,
            bonus_score=bonus_score,
            heroes=heroes,
            joiners=joiners,
        )

    def troops_str(self) -> str:
        return "|".join(
            [
                f"{self.infantry_left():.0f}".center(10),
                f"{self.lancers_left():.0f}".center(10),
                f"{self.marksmen_left():.0f}".center(10),
            ]
        )
