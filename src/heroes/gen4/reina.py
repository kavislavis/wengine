import random

from src.base import BaseStats, TroopKind, FightMode, WidgetBuff, z_adjusted_probability
from src.hero import SSRHero
from src.skills import (
    HeroSkill,
    SkillRng,
    GetMulData,
    OnFightData,
    GetSkillKillsData,
)
from src.tables import DamageStageTable, WidgetBuffTable


class ReinaS1(HeroSkill):
    _mul_map = {
        1: 0.10,
        2: 0.15,
        3: 0.20,
        4: 0.25,
        5: 0.30,
    }

    def on_fight(self, data: OnFightData):
        if self.level > 0:
            self._activations += 1

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.reina_s1:
            return self._mul_map[self.level]

        return 0


class ReinaS2(HeroSkill):
    _chance_map = {
        1: 0.04,
        2: 0.08,
        3: 0.12,
        4: 0.16,
        5: 0.20,
    }

    def __init__(self, level: int, rng: SkillRng = random):
        super().__init__(level, rng)

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.reina_s2_dodge:
            if data.mode == FightMode.CONVERGE:
                p = z_adjusted_probability(
                    trials=data.attacks_by_kind,
                    probability=self._chance_map[self.level],
                    z_score=data.luck,
                )

                return p

            if self._rng.random() < self._chance_map[self.level]:
                # Dodge 100% of damage
                return 1

        return 0


class ReinaS3(HeroSkill):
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

        if (
            data.attacker == TroopKind.LANCERS
            and data.stage is DamageStageTable.reina_s3
        ):
            if data.mode == FightMode.CONVERGE:
                p = z_adjusted_probability(
                    trials=data.attacks_by_kind,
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


class Reina(SSRHero):
    name = "Reina"
    kind = TroopKind.LANCERS

    max_stats = BaseStats(370.29, 370.29)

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
        s1 = ReinaS1(s1_lvl)
        s2 = ReinaS2(s2_lvl, s2_rng)
        s3 = ReinaS3(s3_lvl, s3_rng)

        super().__init__(
            skills=[s1, s2, s3],
            stats=stats,
            widget_lvl=widget_lvl,
            **kwargs,
        )

    def widget_buff(self) -> WidgetBuff:
        return WidgetBuffTable.reina
