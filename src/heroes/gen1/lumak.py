from collections import defaultdict
from typing import Any, List

from src.base import BaseStats, Kinded, TroopKind
from src.damage_stage_table import DamageStageTable
from src.hero import Hero
from src.skills import DamageStage, HeroSkill


class LumakS1(HeroSkill):
    _mul_map = {
        1: 0.04,
        2: 0.08,
        3: 0.12,
        4: 0.16,
        5: 0.20,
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

        if stage is DamageStageTable.lumak_s1:
            return self._mul_map[self.level]

        return 0


class Lumak(Hero):
    name = "Lumak Bokan"
    kind = TroopKind.LANCERS

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
    ):
        s1 = LumakS1(s1_lvl)

        super().__init__(
            skills=[s1],
            stats=stats,
        )
