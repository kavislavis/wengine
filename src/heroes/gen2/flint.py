from src.base import BaseStats, TroopKind, WidgetBuff
from src.hero import SSRHero
from src.skills import HeroSkill, OnFightData, GetMulData
from src.tables import DamageStageTable, WidgetBuffTable


class FlintS1(HeroSkill):
    _mul_map = {
        1: 0.20,
        2: 0.40,
        3: 0.60,
        4: 0.80,
        5: 1.00,
    }

    def on_fight(self, data: OnFightData):
        if self.level > 0:
            self._activations += 1

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if (
            data.attacker is TroopKind.INFANTRY
            and data.stage is DamageStageTable.flint_s1
        ):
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

    def on_fight(self, data: OnFightData):
        if self.level > 0:
            self._activations += 1

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.flint_s2:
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

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.flint_s3:
            return self._mul_map[self.level]

        return 0


class Flint(SSRHero):
    name = "Flint"
    kind = TroopKind.INFANTRY

    max_stats = BaseStats(240.19, 240.19)

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        s2_lvl: int = 0,
        s3_lvl: int = 0,
        widget_lvl: int = 0,
        **kwargs,
    ):
        s1 = FlintS1(s1_lvl)
        s2 = FlintS2(s2_lvl)
        s3 = FlintS3(s3_lvl)

        super().__init__(
            skills=[s1, s2, s3],
            stats=stats,
            widget_lvl=widget_lvl,
            **kwargs,
        )

    def widget_buff(self) -> WidgetBuff:
        return WidgetBuffTable.flint
