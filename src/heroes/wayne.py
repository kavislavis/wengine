from src.base import HeroSkill, BaseStats, DamageStage, TroopKind
from src.hero import SSRHero


class WayneS1(HeroSkill):
    _mul_map = {
        1: 0.20,
        2: 0.40,
        3: 0.60,
        4: 0.80,
        5: 1.00,
    }

    def get_skill_kills(
        self,
        round_index: int,
        stage: DamageStage,
        attacker: TroopKind,
        defender: TroopKind,
        base_kills: float,
        coef: float,
    ) -> float:
        if self.level == 0:
            return 0

        if stage != DamageStage.SKILL_DAMAGE_ABSORB:
            return 0

        if (round_index + 1) % 4 == 0:
            kills = base_kills * self._mul_map[self.level] * coef

            self._activations += 1
            self._kills += kills

            return kills

        return 0


class WayneS2(HeroSkill):
    pass


class WayneS3(HeroSkill):
    pass


class Wayne(SSRHero):
    name = "Wayne"
    kind = TroopKind.MARKSMEN

    def __init__(
        self,
        stats: BaseStats = BaseStats(),
        s1_lvl: int = 1,
        s2_lvl: int = 0,
        s3_lvl: int = 0,
        widget_lvl: int = 0,
    ):
        s1 = WayneS1(s1_lvl)
        s2 = WayneS2(s2_lvl)
        s3 = WayneS3(s3_lvl)

        super().__init__(
            skills=[s1, s2, s3],
            stats=stats,
            widget_lvl=widget_lvl,
        )
