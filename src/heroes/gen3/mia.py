import random
from collections import defaultdict
from typing import Any, List

from src.base import BaseStats, Kinded, TroopKind
from src.damage_stage_table import DamageStageTable
from src.hero import Hero
from src.skills import DamageStage, HeroSkill, SkillRng


class MiaS1Curse:
    level: int
    target: TroopKind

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

    def on_attack(
        self,
        round_index: int,
        kind: TroopKind,
        target: TroopKind,
        curses: defaultdict[int, List[Any]],
    ):
        if self._rng.random() < 0.5:
            round_curses = curses[round_index + 1]
            for curse in round_curses:
                if isinstance(curse, MiaS1Curse) and curse.target == target:
                    curse.level = max(self.level, curse.level)
                    return

            round_curses.append(MiaS1Curse(level=self.level, target=target))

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

        if stage is DamageStageTable.mia_s1:
            for curse in curses[round_index]:
                if isinstance(curse, MiaS1Curse) and curse.target == defender:
                    return self._mul_map[curse.level]

        return 0


class MiaS2(HeroSkill):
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

        if stage is DamageStageTable.mia_s2:
            if self._rng.random() < 0.5:
                return self._mul_map[self.level]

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

    def on_new_round(
        self,
        round_index: int,
        troop_count: Kinded[int],
        curses: defaultdict[int, List[Any]],
    ):
        self._activated = self._rng.random() < 0.4
        if self._activated:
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

        if self._activated and stage is DamageStageTable.mia_s3:
            return self._mul_map[self.level]

        return 0


class Mia(Hero):
    name = "Mia"
    kind = TroopKind.LANCERS

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        s2_lvl: int = 0,
        s3_lvl: int = 0,
        s1_rng: SkillRng = random,
        s2_rng: SkillRng = random,
        s3_rng: SkillRng = random,
    ):
        s1 = MiaS1(s1_lvl, s1_rng)
        s2 = MiaS2(s2_lvl, s2_rng)
        s3 = MiaS3(s3_lvl, s3_rng)

        super().__init__(
            skills=[s1, s2, s3],
            stats=stats,
        )
