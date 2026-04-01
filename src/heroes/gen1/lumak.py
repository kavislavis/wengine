from src.base import BaseStats, TroopKind
from src.hero import Hero
from src.skills import HeroSkill, OnFightData, GetMulData
from src.tables import DamageStageTable


class LumakS1(HeroSkill):
    _mul_map = {
        1: 0.04,
        2: 0.08,
        3: 0.12,
        4: 0.16,
        5: 0.20,
    }

    def on_fight(self, data: OnFightData):
        if self.level > 0:
            self._activations += 1

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.lumak_s1:
            return self._mul_map[self.level]

        return 0


class Lumak(Hero):
    name = "Lumak Bokan"
    kind = TroopKind.LANCERS

    max_stats = BaseStats(140.11, 140.11)

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        **kwargs,
    ):
        s1 = LumakS1(s1_lvl)

        super().__init__(
            skills=[s1],
            stats=stats,
            **kwargs,
        )
