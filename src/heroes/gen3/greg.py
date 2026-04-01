import math
import random
from typing import List

from src.base import BaseStats, TroopKind, FightMode, WidgetBuff, z_adjusted_probability
from src.hero import SSRHero
from src.skills import (
    HeroSkill,
    SkillRng,
    OnNewRoundData,
    GetMulData,
    OnAttackData,
    OnFightData,
)
from src.tables import DamageStageTable, WidgetBuffTable


class GregS1(HeroSkill):
    _active_for: int
    _mul_map = {
        1: 0.10,
        2: 0.20,
        3: 0.30,
        4: 0.40,
        5: 0.50,
    }

    # Only for converging. The point is: for bear this thing will be always
    # reset to 0 as the skill is fully recreated. And for normal fights this
    # will be round_index + 1
    _recorded_rounds: int

    def __init__(self, level: int, rng: SkillRng = random):
        super().__init__(level, rng)
        self._active_for = 0
        self._recorded_rounds = 0

    def on_fight(self, data: OnFightData):
        self._activations = 0
        self._active_for = 0
        self._recorded_rounds = 0

    def on_new_round(self, data: OnNewRoundData):
        self._active_for = max(0, self._active_for - 1)

        if self._rng.random() < 0.2:
            self._activations += 1
            self._active_for = 3

        self._recorded_rounds += 1

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.greg_s1:
            if data.mode == FightMode.CONVERGE:
                p = z_adjusted_probability(
                    trials=data.round_index + 1,
                    probability=0.20,
                    z_score=data.luck,
                )

                # 1 - 0.8^3 = 0.488
                chance = 1 - math.pow(1 - p, min(self._recorded_rounds, 3))

                return self._mul_map[self.level] * chance

            if self._active_for > 0:
                return self._mul_map[self.level]

        return 0


class GregS2(HeroSkill):
    _active_for: int
    _triggered_last_turn: bool

    # for converging
    _attacks_two_turns_ago: List[float]
    _attacks_last_turn: List[float]
    _attacks_this_turn: List[float]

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

        self._attacks_two_turns_ago = []
        self._attacks_last_turn = []
        self._attacks_this_turn = []

    def on_fight(self, data: OnFightData):
        self._active_for = 0
        self._triggered_last_turn = False

        self._attacks_two_turns_ago = []
        self._attacks_last_turn = []
        self._attacks_this_turn = []

    def on_new_round(self, data: OnNewRoundData):
        if self.level == 0:
            return

        self._active_for = max(0, self._active_for - 1)

        if self._triggered_last_turn:
            self._active_for = 2

        self._triggered_last_turn = False

        self._attacks_two_turns_ago = self._attacks_last_turn
        self._attacks_last_turn = self._attacks_this_turn
        self._attacks_this_turn = []

    def on_attack(self, data: OnAttackData) -> bool:
        if self.level == 0:
            return False

        self._attacks_this_turn.append(data.chance)

        if self._rng.random() < 0.2:
            self._activations += 1
            self._triggered_last_turn = True

        return False

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.greg_s2:
            if data.mode == FightMode.CONVERGE:
                p = z_adjusted_probability(
                    trials=data.attack_num,
                    probability=0.2,
                    z_score=data.luck,
                )

                chances = self._attacks_two_turns_ago + self._attacks_last_turn
                chance = 1 - math.prod(1 - (it * p) for it in chances)
                return self._mul_map[self.level] * chance

            if self._active_for > 0:
                return self._mul_map[self.level]

        return 0


class GregS3(HeroSkill):
    _mul_map = {
        1: 0.05,
        2: 0.10,
        3: 0.15,
        4: 0.20,
        5: 0.25,
    }

    def on_fight(self, data: OnFightData):
        if self.level > 0:
            self._activations += 1

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.greg_s3:
            return self._mul_map[self.level]

        return 0


class Greg(SSRHero):
    name = "Greg"
    kind = TroopKind.MARKSMEN

    max_stats = BaseStats(290.23, 290.23)

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        s2_lvl: int = 0,
        s3_lvl: int = 0,
        s1_rng: SkillRng = random,
        s2_rng: SkillRng = random,
        widget_lvl: int = 0,
        **kwargs,
    ):
        s1 = GregS1(s1_lvl, s1_rng)
        s2 = GregS2(s2_lvl, s2_rng)
        s3 = GregS3(s3_lvl)

        super().__init__(
            skills=[s1, s2, s3],
            stats=stats,
            widget_lvl=widget_lvl,
            **kwargs,
        )

    def widget_buff(self) -> WidgetBuff:
        return WidgetBuffTable.greg
