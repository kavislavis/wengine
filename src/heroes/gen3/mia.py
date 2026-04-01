import math
import random

from src.base import BaseStats, TroopKind, FightMode, WidgetBuff
from src.hero import SSRHero
from src.skills import (
    HeroSkill,
    SkillRng,
    OnAttackData,
    GetMulData,
    OnNewRoundData,
    GetSkillKillsData,
)
from src.tables import DamageStageTable, WidgetBuffTable


class MiaS1Curse:
    level: int
    target: TroopKind

    # for converging
    stacks: int

    _mul_map = {
        1: 0.10,
        2: 0.20,
        3: 0.30,
        4: 0.40,
        5: 0.50,
    }

    def __init__(self, level: int, target: TroopKind):
        self.level = level
        self.target = target
        self.stacks = 1


class MiaS1(HeroSkill):
    _mul_map = {
        1: 0.10,
        2: 0.20,
        3: 0.30,
        4: 0.40,
        5: 0.50,
    }

    def __init__(self, level: int, rng: SkillRng):
        super().__init__(level, rng)

    def on_attack(self, data: OnAttackData) -> bool:
        if self._rng.random() < 0.5 or data.mode in (
            FightMode.CONVERGE,
            FightMode.CONVERGE_BEAR,
        ):
            round_curses = data.curses[data.round_index + 1]
            for curse in round_curses:
                if isinstance(curse, MiaS1Curse) and curse.target == data.target:
                    curse.level = max(self.level, curse.level)

                    # too lazy to add level-aware stacks
                    curse.stacks += 1
                    return False

            round_curses.append(MiaS1Curse(level=self.level, target=data.target))

        return False

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.mia_s1:
            for curse in data.curses[data.round_index]:
                if isinstance(curse, MiaS1Curse) and curse.target == data.defender:
                    if data.mode in (FightMode.CONVERGE, FightMode.CONVERGE_BEAR):
                        triggers = curse.stacks
                        chance = 1 - math.pow(0.5, triggers)
                        return self._mul_map[curse.level] * chance

                    return self._mul_map[curse.level]

        return 0


class MiaS2(HeroSkill):
    _mul_map = {
        1: 0.10,
        2: 0.20,
        3: 0.30,
        4: 0.40,
        5: 0.50,
    }

    def __init__(self, level: int, rng: SkillRng):
        super().__init__(level, rng)

    def get_skill_kills(self, data: GetSkillKillsData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.mia_s2:
            if data.mode in (FightMode.CONVERGE, FightMode.CONVERGE_BEAR):
                mul = self._mul_map[self.level] * 0.5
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


class MiaS3(HeroSkill):
    _activated: bool
    _mul_map = {
        1: 0.10,
        2: 0.20,
        3: 0.30,
        4: 0.40,
        5: 0.50,
    }

    def __init__(self, level: int, rng: SkillRng):
        super().__init__(level, rng)
        self._activated = False

    def on_new_round(self, data: OnNewRoundData):
        self._activated = self._rng.random() < 0.4
        if self._activated:
            self._activations += 1

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.mia_s3:
            if data.mode == FightMode.CONVERGE:
                return self._mul_map[self.level] * 0.4

            if self._activated:
                return self._mul_map[self.level]

        return 0


class Mia(SSRHero):
    name = "Mia"
    kind = TroopKind.LANCERS

    max_stats = BaseStats(290.23, 290.23)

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
        s1 = MiaS1(s1_lvl, s1_rng)
        s2 = MiaS2(s2_lvl, s2_rng)
        s3 = MiaS3(s3_lvl, s3_rng)

        super().__init__(
            skills=[s1, s2, s3],
            stats=stats,
            widget_lvl=widget_lvl,
            **kwargs,
        )

    def widget_buff(self) -> WidgetBuff:
        return WidgetBuffTable.mia
