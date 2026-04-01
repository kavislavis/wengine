import math
import random
from typing import List

from src.base import (
    BaseStats,
    TroopKind,
    FightMode,
    WidgetBuff,
    z_adjusted_probability,
    Luck,
)
from src.hero import SSRHero
from src.skills import (
    HeroSkill,
    SkillRng,
    OnAttackData,
    GetMulData,
    OnNewRoundData,
    GetSkillKillsData,
    Curse,
)
from src.tables import DamageStageTable, WidgetBuffTable


class MiaS1Curse(Curse):
    level: int
    target: TroopKind

    # for converging
    stacks: List[float]

    _mul_map = {
        1: 0.10,
        2: 0.20,
        3: 0.30,
        4: 0.40,
        5: 0.50,
    }

    def __init__(self, level: int, target: TroopKind, chance: float):
        self.level = level
        self.target = target
        self.stacks = [chance]

    def get_mul(self, data: GetMulData) -> float:
        if data.stage is DamageStageTable.mia_s1_curse and self.target == data.defender:
            if data.mode == FightMode.CONVERGE:
                p = z_adjusted_probability(
                    trials=data.attack_num,
                    probability=0.5,
                    z_score=data.luck,
                    # z_score=Luck.MEDIAN,
                )

                chance = 1 - math.prod(1 - (stack * p) for stack in self.stacks)
                # print("applied", data.attacker, "->", data.defender, self.stacks, chance)
                return self._mul_map[self.level] * chance

            return self._mul_map[self.level]

        return 0


class MiaS1(HeroSkill):
    def __init__(self, level: int, rng: SkillRng = random):
        super().__init__(level, rng)

    def on_attack(self, data: OnAttackData) -> bool:
        if self.level == 0:
            return False

        if self._rng.random() < 0.5 or data.mode == FightMode.CONVERGE:
            self._activations += 1

            round_curses = data.curses[data.round_index + 1]
            for curse in round_curses:
                if isinstance(curse, MiaS1Curse) and curse.target == data.target:
                    curse.level = max(self.level, curse.level)

                    # too lazy to add level-aware stacks
                    curse.stacks.append(data.chance)
                    # print("added stack", data.kind, "->", data.target, curse.stacks)
                    return False

            # print("added curse", data.kind, "->", data.target, data.chance)
            round_curses.append(
                MiaS1Curse(
                    level=self.level,
                    target=data.target,
                    chance=data.chance,
                )
            )

        return False


class MiaS2(HeroSkill):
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

        if data.stage is DamageStageTable.mia_s2:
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


class MiaS3(HeroSkill):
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

        if data.stage is DamageStageTable.mia_s3:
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
