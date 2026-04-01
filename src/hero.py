from typing import List

from src.base import TroopKind, BaseStats, WidgetBuff
from src.skills import HeroSkill


class Hero:
    name: str
    kind: TroopKind

    stats: BaseStats
    skills: List[HeroSkill]

    max_stats: BaseStats

    def __init__(
        self,
        skills: List[HeroSkill],
        stats: BaseStats = BaseStats(),
    ):
        self.skills = skills
        self.stats = stats

    def s1(self) -> HeroSkill:
        return self.skills[0]


class SSRHero(Hero):
    widget_lvl: int

    def __init__(
        self,
        skills: List[HeroSkill],
        stats: BaseStats = BaseStats(),
        widget_lvl: int = 0,
    ):
        super().__init__(skills, stats)
        self.widget_lvl = widget_lvl

    def widget_buff(self) -> WidgetBuff: ...
