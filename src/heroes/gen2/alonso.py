import random

from src.base import BaseStats, TroopKind, FightMode, WidgetBuff, z_adjusted_probability
from src.hero import SSRHero
from src.skills import (
    HeroSkill,
    SkillRng,
    OnNewRoundData,
    GetMulData,
    OnAttackData,
    GetSkillKillsData,
    OnFightData,
)
from src.tables import DamageStageTable, WidgetBuffTable


class AlonsoS1(HeroSkill):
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

        if data.stage is DamageStageTable.alonso_s1:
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


class AlonsoS2(HeroSkill):
    _active_for: int
    _triggered_last_turn: bool

    _mul_map = {
        1: 0.10,
        2: 0.20,
        3: 0.30,
        4: 0.40,
        5: 0.50,
    }

    def __init__(self, level: int, rng: SkillRng = random):
        super().__init__(level, rng)
        self._active_for = 0
        self._triggered_last_turn = False

    def on_fight(self, data: OnFightData):
        self._active_for = 0
        self._triggered_last_turn = False

    def on_new_round(self, data: OnNewRoundData):
        if self.level == 0:
            return

        self._active_for = max(0, self._active_for - 1)

        if self._triggered_last_turn:
            self._active_for = 2

        self._triggered_last_turn = False

    def on_attack(self, data: OnAttackData) -> bool:
        if self.level == 0:
            return False

        if self._rng.random() < 0.2:
            self._activations += 1
            self._triggered_last_turn = True

        return False

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.alonso_s2:
            if data.mode == FightMode.CONVERGE:
                p = z_adjusted_probability(
                    trials=data.attack_num,
                    probability=0.2,
                    z_score=data.luck,
                )

                return self._mul_map[self.level] * p

            if self._active_for > 0:
                return self._mul_map[self.level]

        return 0


class AlonsoS3(HeroSkill):
    _mul_map = {
        1: 0.10,
        2: 0.20,
        3: 0.30,
        4: 0.40,
        5: 0.50,
    }

    def __init__(self, level: int, rng: SkillRng = random):
        super().__init__(level, rng)

    def get_skill_kills(self, data: GetSkillKillsData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.alonso_s3:
            if data.mode == FightMode.CONVERGE:
                p = z_adjusted_probability(
                    trials=data.attack_num,
                    probability=0.5,
                    z_score=data.luck,
                )

                mul = self._mul_map[self.level] * p
                kills = data.base_kills * (1 + mul) * data.coef - data.base_kills

                self._kills += kills
                return kills

            if self._rng.random() < 0.5:
                self._activations += 1

                mul = self._mul_map[self.level]
                kills = data.base_kills * (1 + mul) * data.coef - data.base_kills

                self._kills += kills
                return kills

        return 0


class Alonso(SSRHero):
    name = "Alonso"
    kind = TroopKind.MARKSMEN

    max_stats = BaseStats(240.19, 240.19)

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        s2_lvl: int = 0,
        s3_lvl: int = 0,
        s1_rng: SkillRng = random,
        s2_rng: SkillRng = random,
        s3_rng: SkillRng = random,
        widget_lvl: int = 0,
        **kwargs,
    ):
        s1 = AlonsoS1(s1_lvl, s1_rng)
        s2 = AlonsoS2(s2_lvl, s2_rng)
        s3 = AlonsoS3(s3_lvl, s3_rng)

        super().__init__(
            skills=[s1, s2, s3],
            stats=stats,
            widget_lvl=widget_lvl,
            **kwargs,
        )

    def widget_buff(self) -> WidgetBuff:
        return WidgetBuffTable.alonso
