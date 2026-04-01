from dataclasses import dataclass
from typing import Optional, Type

from src.base import BaseStats, Kinded, TroopKind
from src.hero import Hero
from src.skills import SkillSet, Skill
from src.troops import Troop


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

    def troops_str(self) -> str:
        return "/".join(
            [
                f"{self.infantry_left():.3f}",
                f"{self.lancers_left():.3f}",
                f"{self.marksmen_left():.3f}",
            ]
        )
