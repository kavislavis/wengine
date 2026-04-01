import math
import random

from src.base import BaseStats, TroopKind, FightMode, WidgetBuff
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

    def __init__(self, level: int, rng: SkillRng):
        super().__init__(level, rng)
        self._active_for = 0

    def on_fight(self, data: OnFightData):
        self._active_for = 0

    def on_new_round(self, data: OnNewRoundData):
        self._active_for = max(0, self._active_for - 1)

        if self._rng.random() < 0.2:
            self._active_for = 3

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.greg_s1:
            if data.mode == FightMode.CONVERGE:
                # 1 - 0.8^3 = 0.488
                return self._mul_map[self.level] * 0.488

            if data.mode == FightMode.CONVERGE_BEAR:
                return self._mul_map[self.level] * 0.2

            if self._active_for > 0:
                return self._mul_map[self.level]

        return 0


class GregS2(HeroSkill):
    _active_for: int
    _triggered_last_turn: bool

    # for converging
    _attacks_two_turns_ago: int
    _attacks_last_turn: int
    _attacks_this_turn: int

    _mul_map = {
        1: 0.10,
        2: 0.20,
        3: 0.30,
        4: 0.40,
        5: 0.50,
    }

    def __init__(self, level: int, rng: SkillRng):
        super().__init__(level, rng)
        self._active_for = 0
        self._triggered_last_turn = False

        self._attacks_two_turns_ago = 0
        self._attacks_last_turn = 0
        self._attacks_this_turn = 0

    def on_fight(self, data: OnFightData):
        self._active_for = 0
        self._triggered_last_turn = False

        self._attacks_two_turns_ago = 0
        self._attacks_last_turn = 0
        self._attacks_this_turn = 0

    def on_new_round(self, data: OnNewRoundData):
        if self.level == 0:
            return

        self._active_for = max(0, self._active_for - 1)

        if self._triggered_last_turn:
            self._active_for = 2

        self._triggered_last_turn = False

        self._attacks_two_turns_ago = self._attacks_last_turn
        self._attacks_last_turn = self._attacks_this_turn
        self._attacks_this_turn = 0

    def on_attack(self, data: OnAttackData) -> bool:
        if self.level == 0:
            return False

        self._attacks_this_turn += 1

        if self._rng.random() < 0.2:
            self._activations += 1
            self._triggered_last_turn = True

        return False

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.greg_s2:
            if data.mode == FightMode.CONVERGE:
                triggers = self._attacks_two_turns_ago + self._attacks_last_turn
                chance = 1 - math.pow(0.8, triggers)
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
