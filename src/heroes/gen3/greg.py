import random
from collections import defaultdict
from typing import Any, List

from src.base import BaseStats, Kinded, TroopKind
from src.damage_stage_table import DamageStageTable
from src.hero import Hero
from src.skills import DamageStage, HeroSkill, SkillRng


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

    def on_new_round(
        self,
        round_index: int,
        troop_count: Kinded[int],
        curses: defaultdict[int, List[Any]],
    ):
        self._active_for = max(0, self._active_for - 1)

        if self._rng.random() < 0.2:
            self._active_for = 3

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

        if self._active_for > 0 and stage is DamageStageTable.greg_s1:
            return self._mul_map[self.level]

        return 0


class GregS2(HeroSkill):
    _active_for: int
    _triggered_last_turn: bool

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

    def on_new_round(
        self,
        round_index: int,
        troop_count: Kinded[int],
        curses: defaultdict[int, List[Any]],
    ):
        if self.level == 0:
            return

        self._active_for = max(0, self._active_for - 1)

        if self._triggered_last_turn:
            self._active_for = 2

        self._triggered_last_turn = False

    def on_attack(
        self,
        round_index: int,
        kind: TroopKind,
        target: TroopKind,
        curses: defaultdict[int, List[Any]],
    ):
        if self.level == 0:
            return

        if self._rng.random() < 0.2:
            self._activations += 1
            self._triggered_last_turn = True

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

        if stage is DamageStageTable.greg_s2 and self._active_for > 0:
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

        if stage is DamageStageTable.greg_s3:
            return self._mul_map[self.level]

        return 0


class Greg(Hero):
    name = "Greg"
    kind = TroopKind.MARKSMEN

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        s2_lvl: int = 0,
        s3_lvl: int = 0,
        s1_rng: SkillRng = random,
        s2_rng: SkillRng = random,
    ):
        s1 = GregS1(s1_lvl, s1_rng)
        s2 = GregS2(s2_lvl, s2_rng)
        s3 = GregS3(s3_lvl)

        super().__init__(
            skills=[s1, s2, s3],
            stats=stats,
        )
