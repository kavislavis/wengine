from src.base import HeroSkill, BaseStats, Kinded, DamageStage, TroopKind
from src.damage_stage_table import DamageStageTable
from src.hero import SSRHero


class ReinaS1(HeroSkill):
    _mul_map = {
        1: 0.10,
        2: 0.15,
        3: 0.20,
        4: 0.25,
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

        if stage is DamageStageTable.reina_s1:
            return self._mul_map[self.level]

        return 0


class ReinaS2(HeroSkill):
    pass



class ReinaS3(HeroSkill):
    pass

class Reina(SSRHero):
    name = "Reina"
    kind = TroopKind.LANCERS

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 1,
        s2_lvl: int = 0,
        s3_lvl: int = 0,
        widget_lvl: int = 0,
    ):
        s1 = ReinaS1(s1_lvl)
        s2 = ReinaS2(s2_lvl)
        s3 = ReinaS3(s3_lvl)

        super().__init__(
            skills=[s1, s2, s3],
            stats=stats,
            widget_lvl=widget_lvl,
        )
