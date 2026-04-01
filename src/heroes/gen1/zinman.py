from collections import defaultdict
from typing import Any, List

from src.base import BaseStats, Kinded, TroopKind
from src.damage_stage_table import DamageStageTable
from src.hero import Hero
from src.skills import DamageStage, HeroSkill


class ZinmanS1(HeroSkill):
    _mul_map = {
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

        if stage is DamageStageTable.zinman_s1_def:
            return self._mul_map[self.level]

        if stage is DamageStageTable.zinman_s1_hp:
            return self._mul_map[self.level]

        return 0


class ZinmanS3(HeroSkill):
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

        if stage is DamageStageTable.zinman_s3:
            return self._mul_map[self.level]

        return 0


class Zinman(Hero):
    name = "Zinman"
    kind = TroopKind.MARKSMEN

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        s3_lvl: int = 0,
    ):
        s1 = ZinmanS1(s1_lvl)
        s3 = ZinmanS3(s3_lvl)

        super().__init__(
            skills=[s1, s3],
            stats=stats,
        )
