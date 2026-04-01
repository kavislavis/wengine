from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import TypeVar, Generic, Mapping, Optional


class TroopKind(StrEnum):
    INFANTRY = "infantry"
    LANCERS = "lancers"
    MARKSMEN = "marksmen"


class FightMode(StrEnum):
    NORMAL = "normal"
    CONVERGE = "converge"
    CONVERGE_BEAR = "converge_bear"


T = TypeVar("T")


class Kinded(dict[TroopKind, T], Generic[T]):
    def __init__(
        self,
        data: Mapping[TroopKind, T] | None = None,
        /,
        infantry: Optional[T] = None,
        lancers: Optional[T] = None,
        marksmen: Optional[T] = None,
    ):
        super().__init__()
        if data:
            self.update(data)

        if infantry is not None:
            self.infantry = infantry

        if lancers is not None:
            self.lancers = lancers

        if marksmen is not None:
            self.marksmen = marksmen

    @property
    def infantry(self) -> T:
        return self[TroopKind.INFANTRY]

    @property
    def lancers(self) -> T:
        return self[TroopKind.LANCERS]

    @property
    def marksmen(self) -> T:
        return self[TroopKind.MARKSMEN]

    @infantry.setter
    def infantry(self, value: T) -> None:
        self[TroopKind.INFANTRY] = value

    @lancers.setter
    def lancers(self, value: T) -> None:
        self[TroopKind.LANCERS] = value

    @marksmen.setter
    def marksmen(self, value: T) -> None:
        self[TroopKind.MARKSMEN] = value


@dataclass
class BaseStats:
    attack_pct: float = 0
    defense_pct: float = 0
    lethality_pct: float = 0
    health_pct: float = 0


@dataclass
class StatMultipliers:
    attack_mul: float = 1
    defense_mul: float = 1
    lethality_mul: float = 1
    health_mul: float = 1


@dataclass
class BattleReport:
    total_rounds: int
    left_attacker: Kinded[float]
    left_defender: Kinded[float]


class WidgetBuff(StrEnum):
    RALLY_ATTACK = "rally_attack"
    RALLY_DEFENSE = "rally_defense"
    RALLY_LETHALITY = "rally_lethality"
    RALLY_HEALTH = "rally_health"

    GARRISON_ATTACK = "garrison_attack"
    GARRISON_DEFENSE = "garrison_defense"
    GARRISON_LETHALITY = "garrison_lethality"
    GARRISON_HEALTH = "garrison_health"
