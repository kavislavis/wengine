from src.base import BaseStats, TroopKind
from src.hero import Hero
from src.skills import HeroSkill, OnFightData, GetMulData
from src.tables import DamageStageTable


class JessieS1(HeroSkill):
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

        if data.stage is DamageStageTable.jessie_s1:
            return self._mul_map[self.level]

        return 0


class JessieS2(HeroSkill):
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

        if data.stage is DamageStageTable.jessie_s2:
            return self._mul_map[self.level]

        return 0


class Jessie(Hero):
    name = "Jessie"
    kind = TroopKind.LANCERS

    max_stats = BaseStats(140.11, 140.11)

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        s2_lvl: int = 0,
        **kwargs,
    ):
        s1 = JessieS1(s1_lvl)
        s2 = JessieS2(s2_lvl)

        super().__init__(
            skills=[s1, s2],
            stats=stats,
            **kwargs,
        )
