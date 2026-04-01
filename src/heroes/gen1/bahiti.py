import random

from src.base import (
    BaseStats,
    TroopKind,
    FightMode,
    z_adjusted_probability,
)
from src.hero import Hero
from src.skills import HeroSkill, SkillRng, OnFightData, GetMulData
from src.tables import DamageStageTable


class BahitiS1(HeroSkill):
    _mul_map = {
        1: 0.04,
        2: 0.08,
        3: 0.12,
        4: 0.16,
        5: 0.20,
    }

    def on_fight(self, data: OnFightData):
        if self.level > 0:
            self._activations += 1

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.bahiti_s1:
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

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.bahiti_s2:
            if data.mode == FightMode.CONVERGE:
                p = z_adjusted_probability(
                    trials=data.attack_num,
                    probability=0.5,
                    z_score=data.luck,
                )

                return self._mul_map[self.level] * p

            if self._rng.random() < 0.5:
                self._activations += 1
                return self._mul_map[self.level]

        return 0


class Bahiti(Hero):
    name = "Bahiti"
    kind = TroopKind.MARKSMEN
    max_stats = BaseStats(140.11, 140.11)

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        s2_lvl: int = 0,
        s2_rng: SkillRng = random,
        **kwargs,
    ):
        s1 = BahitiS1(s1_lvl)
        s2 = BahitiS2(s2_lvl, s2_rng)

        super().__init__(
            skills=[s1, s2],
            stats=stats,
            **kwargs,
        )
