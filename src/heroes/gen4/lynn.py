import random

from src.base import BaseStats, TroopKind, FightMode, WidgetBuff, z_adjusted_probability
from src.hero import SSRHero
from src.skills import (
    HeroSkill,
    OnFightData,
    GetMulData,
    SkillRng,
    OnNewRoundData,
    OnAttackData,
)
from src.tables import DamageStageTable, WidgetBuffTable


class LynnS1(HeroSkill):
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

        if data.stage is DamageStageTable.lynn_s1:
            if data.mode == FightMode.CONVERGE:
                p = z_adjusted_probability(
                    trials=data.round_index + 1,
                    probability=0.4,
                    z_score=data.luck,
                )

                return self._mul_map[self.level] * p

            if self._activated:
                return self._mul_map[self.level]

        return 0


class LynnS2(HeroSkill):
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

        if data.stage is DamageStageTable.lynn_s2:
            return self._mul_map[self.level]

        return 0


class LynnS3(HeroSkill):
    _stacks: int
    _attacks: int
    _mul_map = {
        1: 0.01,
        2: 0.02,
        3: 0.03,
        4: 0.04,
        5: 0.05,
    }

    def __init__(self, level: int):
        super().__init__(level)
        self._stacks = 0
        self._attacks = 0

    def on_fight(self, data: OnFightData):
        self._stacks = 0
        self._attacks = 0

    def on_attack(self, data: OnAttackData) -> bool:
        if self.level == 0:
            return False

        if data.kind == TroopKind.MARKSMEN:
            self._attacks += 1
            if self._attacks % 3 == 0:
                self._activations += 1
                self._stacks += 1

        return False

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if (
            data.attacker == TroopKind.MARKSMEN
            and data.stage is DamageStageTable.lynn_s3
        ):
            per_stack = self._mul_map[self.level]
            return self._stacks * per_stack

        return 0


class Lynn(SSRHero):
    name = "Lynn"
    kind = TroopKind.MARKSMEN

    max_stats = BaseStats(370.29, 370.29)

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        s2_lvl: int = 0,
        s3_lvl: int = 0,
        s1_rng: SkillRng = random,
        widget_lvl: int = 0,
        **kwargs,
    ):
        s1 = LynnS1(s1_lvl, s1_rng)
        s2 = LynnS2(s2_lvl)
        s3 = LynnS3(s3_lvl)

        super().__init__(
            skills=[s1, s2, s3],
            stats=stats,
            widget_lvl=widget_lvl,
            **kwargs,
        )

    def widget_buff(self) -> WidgetBuff:
        return WidgetBuffTable.lynn
