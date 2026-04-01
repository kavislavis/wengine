from collections import defaultdict
from typing import Any, List

from src.base import BaseStats, Kinded, TroopKind
from src.damage_stage_table import DamageStageTable
from src.hero import Hero
from src.skills import DamageStage, HeroSkill


class FlintS1(HeroSkill):
    _mul_map = {
        1: 0.20,
        2: 0.40,
        3: 0.60,
        4: 0.80,
        5: 1.00,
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

        if attacker is TroopKind.INFANTRY and stage is DamageStageTable.flint_s1:
            return self._mul_map[self.level]

        return 0


class FlintS2(HeroSkill):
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

        if stage is DamageStageTable.flint_s2:
            return self._mul_map[self.level]

        return 0


class FlintS3(HeroSkill):
    _mul_map = {
        1: 0.05,
        2: 0.10,
        3: 0.15,
        4: 0.20,
        5: 0.25,
    }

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

        if stage is DamageStageTable.flint_s3:
            return self._mul_map[self.level]

        return 0


class Flint(Hero):
    name = "Flint"
    kind = TroopKind.INFANTRY

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        s2_lvl: int = 0,
        s3_lvl: int = 0,
    ):
        s1 = FlintS1(s1_lvl)
        s2 = FlintS2(s2_lvl)
        s3 = FlintS3(s3_lvl)

        super().__init__(
            skills=[s1, s2, s3],
            stats=stats,
        )
