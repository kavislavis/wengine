from src.base import BaseStats, TroopKind, WidgetBuff
from src.hero import SSRHero
from src.skills import HeroSkill, OnFightData, GetMulData
from src.tables import DamageStageTable, WidgetBuffTable


class ZinmanS1(HeroSkill):
    _mul_map = {
        1: 0.02,
        2: 0.04,
        3: 0.06,
        4: 0.08,
        5: 0.10,
    }

    def on_fight(self, data: OnFightData):
        if self.level > 0:
            self._activations += 1

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.zinman_s1_def:
            return self._mul_map[self.level]

        if data.stage is DamageStageTable.zinman_s1_hp:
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

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.zinman_s3:
            return self._mul_map[self.level]

        return 0


class Zinman(SSRHero):
    name = "Zinman"
    kind = TroopKind.MARKSMEN

    max_stats = BaseStats(200.16, 200.16)

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        s3_lvl: int = 0,
        widget_lvl: int = 0,
        **kwargs,
    ):
        s1 = ZinmanS1(s1_lvl)
        s3 = ZinmanS3(s3_lvl)

        super().__init__(
            skills=[s1, s3],
            stats=stats,
            widget_lvl=widget_lvl,
            **kwargs,
        )

    def widget_buff(self) -> WidgetBuff:
        return WidgetBuffTable.zinman
