from src.base import BaseStats, TroopKind, WidgetBuff
from src.hero import SSRHero
from src.skills import HeroSkill, OnFightData, GetMulData
from src.tables import DamageStageTable, WidgetBuffTable


class JeroS1(HeroSkill):
    _mul_map = {
        1: 0.05,
        2: 0.10,
        3: 0.15,
        4: 0.20,
        5: 0.25,
    }

    def on_fight(self, data: OnFightData):
        self._activations = 0

        if self.level > 0:
            self._activations += 1

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.jero_s1:
            return self._mul_map[self.level]

        return 0


class JeroS2(HeroSkill):
    _mul_map = {
        1: 0.05,
        2: 0.10,
        3: 0.15,
        4: 0.20,
        5: 0.25,
    }

    def on_fight(self, data: OnFightData):
        self._activations = 0

        if self.level > 0:
            self._activations += 1

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.jero_s2:
            return self._mul_map[self.level]

        return 0


class JeroS3(HeroSkill):
    _mul_map = {
        1: 0.06,
        2: 0.12,
        3: 0.18,
        4: 0.24,
        5: 0.30,
    }

    def on_fight(self, data: OnFightData):
        self._activations = 0

        if self.level > 0:
            self._activations += 1

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if data.stage is DamageStageTable.jero_s3:
            if data.round_index >= 4 and data.round_index % 4 in (0, 1):
                return self._mul_map[self.level]

        return 0


class Jero(SSRHero):
    name = "Jero"
    kind = TroopKind.INFANTRY

    max_stats = BaseStats(260.20, 260.20)

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        s2_lvl: int = 0,
        s3_lvl: int = 0,
        widget_lvl: int = 0,
        **kwargs,
    ):
        s1 = JeroS1(s1_lvl)
        s2 = JeroS2(s2_lvl)
        s3 = JeroS3(s3_lvl)

        super().__init__(
            skills=[s1, s2, s3],
            stats=stats,
            widget_lvl=widget_lvl,
            **kwargs,
        )

    def widget_buff(self) -> WidgetBuff:
        return WidgetBuffTable.jero
