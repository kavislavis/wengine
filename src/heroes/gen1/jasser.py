from src.base import BaseStats, TroopKind
from src.hero import Hero
from src.skills import HeroSkill, GetMulData, OnFightData
from src.tables import DamageStageTable


class JasserS1(HeroSkill):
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

        if data.stage is DamageStageTable.jasser_s1:
            return self._mul_map[self.level]

        return 0


class Jasser(Hero):
    name = "Jasser"
    kind = TroopKind.MARKSMEN

    max_stats = BaseStats(140.11, 140.11)

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        **kwargs,
    ):
        s1 = JasserS1(s1_lvl)

        super().__init__(
            skills=[s1],
            stats=stats,
            **kwargs,
        )
