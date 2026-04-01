from src.base import BaseStats, TroopKind, WidgetBuff
from src.hero import SSRHero
from src.skills import HeroSkill, OnFightData, GetMulData, OnAttackData, OnNewRoundData
from src.tables import DamageStageTable, WidgetBuffTable


class AhmoseS1(HeroSkill):
    _attacked: int
    _active_for: int
    _triggered_last_turn: bool

    _mm_mul_map = {
        1: 0.10,
        2: 0.15,
        3: 0.20,
        4: 0.25,
        5: 0.30,
    }
    _inf_mul_map = {
        1: 0.10,
        2: 0.25,
        3: 0.40,
        4: 0.55,
        5: 0.70,
    }

    def __init__(self, level: int):
        super().__init__(level)
        self._attacked = 0
        self._active_for = 0
        self._triggered_last_turn = False

    def on_fight(self, data: OnFightData):
        self._attacked = 0
        self._active_for = 0
        self._triggered_last_turn = False

    def on_new_round(self, data: OnNewRoundData):
        if self.level == 0:
            return

        self._active_for = max(0, self._active_for - 1)

        if self._triggered_last_turn:
            self._active_for = 2

        self._triggered_last_turn = False

    def on_attack(self, data: OnAttackData) -> bool:
        if self.level == 0:
            return False

        if data.kind == TroopKind.INFANTRY:
            self._attacked += 1

            if self._attacked == 4:
                self._attacked = -1
                self._activations += 1
                self._triggered_last_turn = True
                return True

        return False

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if self._active_for > 0 and data.stage is DamageStageTable.ahmose_s1:
            if data.defender in (TroopKind.MARKSMEN, TroopKind.LANCERS):
                return self._mm_mul_map[self.level]

            if data.defender == TroopKind.INFANTRY:
                return self._inf_mul_map[self.level]

        return 0


class AhmoseS2(HeroSkill):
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
            and data.stage is DamageStageTable.ahmose_s2
        ):
            return self._mul_map[self.level]

        return 0


class AhmoseS3(HeroSkill):
    _active_for: int
    _target: TroopKind
    _next_turn_target: TroopKind
    _triggered_last_turn: bool

    _inf_map = {
        1: 0.12,
        2: 0.24,
        3: 0.36,
        4: 0.48,
        5: 0.60,
    }
    _target_map = {
        1: 0.05,
        2: 0.10,
        3: 0.15,
        4: 0.20,
        5: 0.25,
    }

    def __init__(self, level: int):
        super().__init__(level)
        self._active_for = 0
        self._target = TroopKind.INFANTRY
        self._next_turn_target = TroopKind.INFANTRY
        self._triggered_last_turn = False

    def on_fight(self, data: OnFightData):
        self._active_for = 0
        self._target = TroopKind.INFANTRY
        self._next_turn_target = TroopKind.INFANTRY
        self._triggered_last_turn = False

    def on_new_round(self, data: OnNewRoundData):
        if self.level == 0:
            return

        self._active_for = max(0, self._active_for - 1)

        if self._triggered_last_turn:
            self._active_for = 1
            self._target = self._next_turn_target

        self._triggered_last_turn = False

    def on_attack(self, data: OnAttackData) -> bool:
        if self.level == 0:
            return False

        if data.kind == TroopKind.INFANTRY:
            self._activations += 1
            self._target = data.target
            self._next_turn_target = data.target
            self._triggered_last_turn = True

        return False

    def get_mul(self, data: GetMulData) -> float:
        if self.level == 0:
            return 0

        if self._active_for > 0:
            if (
                data.stage is DamageStageTable.ahmose_s3_inf
                and data.attacker == TroopKind.INFANTRY
            ):
                return self._inf_map[self.level]

            if (
                data.stage is DamageStageTable.ahmose_s3_target
                and data.defender == self._target
            ):
                return self._target_map[self.level]

        return 0


class Ahmose(SSRHero):
    name = "Ahmose"
    kind = TroopKind.INFANTRY

    max_stats = BaseStats(370.29, 370.29)

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 0,
        s2_lvl: int = 0,
        s3_lvl: int = 0,
        widget_lvl: int = 0,
        **kwargs,
    ):
        s1 = AhmoseS1(s1_lvl)
        s2 = AhmoseS2(s2_lvl)
        s3 = AhmoseS3(s3_lvl)

        super().__init__(
            skills=[s1, s2, s3],
            stats=stats,
            widget_lvl=widget_lvl,
            **kwargs,
        )

    def widget_buff(self) -> WidgetBuff:
        return WidgetBuffTable.ahmose
