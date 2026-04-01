import random
from collections import defaultdict
from typing import Any, List

from src.base import BaseStats, Kinded, TroopKind
from src.damage_stage_table import DamageStageTable
from src.hero import Hero
from src.skills import DamageStage, HeroSkill, SkillRng


class BahitiS1(HeroSkill):
    _mul_map = {
        1: 0.04,
        2: 0.08,
        3: 0.12,
        4: 0.16,
        5: 0.20,
    }

    def on_fight(self, troop_count: Kinded[int]):
        if self.level > 0:
            self._activations += 1

    def get_mul(
        self,
        round_index: int,
        stage: DamageStage,
        attacker: TroopKind,
        defender: TroopKind,
        curses: defaultdict[int, List[Any]],
    ) -> float:
        if self.level == 0:
            return 0

        if stage is DamageStageTable.bahiti_s1:
            return self._mul_map[self.level]

        return 0


class BahitiS2(HeroSkill):
    _mul_map = {
        1: 0.10,
        2: 0.20,
        3: 0.30,
        4: 0.40,
        5: 0.50,
    }

    def __init__(self, level: int, rng: SkillRng = random):
        super().__init__(level, rng)

    def get_mul(
        self,
        round_index: int,
        stage: DamageStage,
        attacker: TroopKind,
        defender: TroopKind,
        curses: defaultdict[int, List[Any]],
    ) -> float:
        if self.level == 0:
            return 0

        if stage is DamageStageTable.bahiti_s2:
            if self._rng.random() < 0.5:
                return self._mul_map[self.level]

        return 0


class Bahiti(Hero):
    name = "Bahiti"
    kind = TroopKind.MARKSMEN

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        s2_lvl: int = 0,
        s2_rng: SkillRng = random,
    ):
        s1 = BahitiS1(s1_lvl)
        s2 = BahitiS2(s2_lvl, s2_rng)

        super().__init__(
            skills=[s1, s2],
            stats=stats,
        )
