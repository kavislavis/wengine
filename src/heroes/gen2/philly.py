import random
from collections import defaultdict
from typing import Any, List

from src.base import BaseStats, Kinded, TroopKind
from src.damage_stage_table import DamageStageTable
from src.hero import Hero
from src.skills import DamageStage, HeroSkill, SkillRng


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

        if stage is DamageStageTable.philly_s1_atk:
            return self._atk_map[self.level]

        if stage is DamageStageTable.philly_s1_def:
            return self._def_map[self.level]

        return 0


class PhillyS2(HeroSkill):
    _mul_map = {
        1: 0.10,
        2: 0.20,
        3: 0.30,
        4: 0.40,
        5: 0.50,
    }

    def __init__(self, level: int, rng: SkillRng):
        super().__init__(level, rng)

    def get_skill_kills(
        self,
        round_index: int,
        stage: DamageStage,
        attacker: TroopKind,
        defender: TroopKind,
        base_kills: float,
        coef: float,
        curses: defaultdict[int, List[Any]],
    ) -> float:
        if self.level == 0:
            return 0

        if stage is DamageStageTable.philly_s2:
            if self._rng.random() < 0.36:
                self._activations += 1

                mul = self._mul_map[self.level]
                kills = base_kills * (1 + mul) * coef - base_kills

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

        if self._activated and stage is DamageStageTable.philly_s3:
            return self._mul_map[self.level]

        return 0


class Philly(Hero):
    name = "Philly"
    kind = TroopKind.LANCERS

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        s2_lvl: int = 0,
        s3_lvl: int = 0,
        s2_rng: SkillRng = random,
        s3_rng: SkillRng = random,
    ):
        s1 = PhillyS1(s1_lvl)
        s2 = PhillyS2(s2_lvl, s2_rng)
        s3 = PhillyS3(s3_lvl, s3_rng)

        super().__init__(
            skills=[s1, s2, s3],
            stats=stats,
        )
