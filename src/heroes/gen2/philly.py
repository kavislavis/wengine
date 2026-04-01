import random

from src.base import BaseStats, TroopKind, FightMode, WidgetBuff, z_adjusted_probability
from src.hero import SSRHero
from src.skills import (
    HeroSkill,
    SkillRng,
    OnFightData,
    GetMulData,
    GetSkillKillsData,
    OnNewRoundData,
)
from src.tables import DamageStageTable, WidgetBuffTable


class PhillyS1(HeroSkill):
    _atk_map = {
        1: 0.03,
        2: 0.06,
        3: 0.09,
        4: 0.12,
        5: 0.15,
    }
    _def_map = {
        1: 0.02,
        2: 0.04,
        3: 0.06,
        4: 0.08,
        5: 0.10,
    }

    def on_fight(self, data: OnFightData):
        if self.level > 0:
            self._activations += 1

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.philly_s1_atk:
            return self._atk_map[self.level]

        if data.stage is DamageStageTable.philly_s1_def:
            return self._def_map[self.level]

        return 0


class PhillyS2(HeroSkill):
    _mul_map = {
        1: 0.20,
        2: 0.40,
        3: 0.60,
        4: 0.80,
        5: 1.00,
    }

    def __init__(self, level: int, rng: SkillRng = random):
        super().__init__(level, rng)

    def get_skill_kills(self, data: GetSkillKillsData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.philly_s2:
            if data.mode == FightMode.CONVERGE:
                p = z_adjusted_probability(
                    trials=data.attack_num,
                    probability=0.25,
                    z_score=data.luck,
                )

                mul = self._mul_map[self.level] * p
                kills = data.base_kills * (1 + mul) * data.coef - data.base_kills

                self._kills += kills
                return kills

            if self._rng.random() < 0.25:
                self._activations += 1

                mul = self._mul_map[self.level]
                kills = data.base_kills * (1 + mul) * data.coef - data.base_kills

                self._kills += kills
                return kills

        return 0


class PhillyS3(HeroSkill):
    _activated: bool
    _mul_map = {
        1: 0.10,
        2: 0.20,
        3: 0.30,
        4: 0.40,
        5: 0.50,
    }

    def __init__(self, level: int, rng: SkillRng = random):
        super().__init__(level, rng)
        self._activated = False

    def on_new_round(self, data: OnNewRoundData):
        self._activated = self._rng.random() < 0.4
        if self._activated:
            self._activations += 1

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.philly_s3:
            if data.mode == FightMode.CONVERGE:
                return self._mul_map[self.level] * 0.4

            if self._activated:
                return self._mul_map[self.level]

        return 0


class Philly(SSRHero):
    name = "Philly"
    kind = TroopKind.LANCERS

    max_stats = BaseStats(240.19, 240.19)

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        s2_lvl: int = 0,
        s3_lvl: int = 0,
        s2_rng: SkillRng = random,
        s3_rng: SkillRng = random,
        widget_lvl: int = 0,
        **kwargs,
    ):
        s1 = PhillyS1(s1_lvl)
        s2 = PhillyS2(s2_lvl, s2_rng)
        s3 = PhillyS3(s3_lvl, s3_rng)

        super().__init__(
            skills=[s1, s2, s3],
            stats=stats,
            widget_lvl=widget_lvl,
            **kwargs,
        )

    def widget_buff(self) -> WidgetBuff:
        return WidgetBuffTable.philly
