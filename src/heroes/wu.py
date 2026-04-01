from src.base import HeroSkill, BaseStats, Kinded, DamageStage, TroopKind
from src.damage_stage_table import DamageStageTable
from src.hero import SSRHero


class WuS1(HeroSkill):
    _normal_mul_map = {
        1: 0.05,
        2: 0.10,
        3: 0.15,
        4: 0.20,
        5: 0.25,
    }
    _skill_mul_map = {
        1: 0.06,
        2: 0.12,
        3: 0.18,
        4: 0.24,
        5: 0.30,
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
    ) -> float:
        if self.level == 0:
            return 0

        if defender != TroopKind.INFANTRY:
            return 0

        if stage is DamageStageTable.wu_s1_normal:
            return self._normal_mul_map[self.level]

        if stage is DamageStageTable.wu_s1_skill:
            return self._skill_mul_map[self.level]

        return 0


class WuS2(HeroSkill):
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
    ) -> float:
        if self.level == 0:
            return 0

        if stage is DamageStageTable.wu_s2:
            return self._mul_map[self.level]

        return 0


class WuS3(HeroSkill):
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

    def get_damage_mul(
        self,
        round_index: int,
        stage: DamageStage,
        attacker: TroopKind,
        defender: TroopKind,
    ) -> float:
        if self.level == 0:
            return 0

        if stage is DamageStageTable.wu_s3:
            return self._mul_map[self.level]

        return 0


class Wu(SSRHero):
    name = "Wu Ming"
    kind = TroopKind.INFANTRY

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 1,
        s2_lvl: int = 0,
        s3_lvl: int = 0,
        widget_lvl: int = 0,
    ):
        s1 = WuS1(s1_lvl)
        s2 = WuS2(s2_lvl)
        s3 = WuS3(s3_lvl)

        super().__init__(
            skills=[s1, s2, s3],
            stats=stats,
            widget_lvl=widget_lvl,
        )
