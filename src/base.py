from __future__ import annotations

import math
from dataclasses import dataclass, field
from enum import StrEnum, Enum
from typing import TypeVar, Generic, Mapping, Optional


class TroopKind(StrEnum):
    INFANTRY = "infantry"
    LANCERS = "lancers"
    MARKSMEN = "marksmen"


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

    def mul_by(self, mul: float):
        return BaseStats(
            attack_pct=self.attack_pct * mul,
            defense_pct=self.defense_pct * mul,
            lethality_pct=self.lethality_pct * mul,
            health_pct=self.health_pct * mul,
        )

    def div_by(self, div: float):
        return BaseStats(
            attack_pct=self.attack_pct / div,
            defense_pct=self.defense_pct / div,
            lethality_pct=self.lethality_pct / div,
            health_pct=self.health_pct / div,
        )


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


class Luck(float, Enum):
    EXTREME_BAD_LUCK = -0.6
    BAD_LUCK = -0.4
    SLIGHT_BAD_LUCK = -0.2
    MEDIAN = 0
    SLIGHT_GOOD_LUCK = 0.2
    GOOD_LUCK = 0.4
    EXTREME_GOOD_LUCK = 0.6


class FightMode(StrEnum):
    NORMAL = "NORMAL"
    CONVERGE = "CONVERGE"


def z_adjusted_probability(
    trials: float,
    probability: float,
    z_score: Luck,
):
    # μ = np
    mean = trials * probability

    # σ = sqrt(n * p * (1−p))
    deviation = math.sqrt(trials * probability * (1 - probability))

    # k = μ + zσ
    procs = mean + z_score * deviation

    # Clamp for small n
    procs = min(max(procs, 0.0), trials)

    return procs / trials


@dataclass
class AttackNums:
    total: float = 0
    by: Kinded[float] = field(
        default_factory=lambda: Kinded[float](infantry=0, lancers=0, marksmen=0)
    )
    on: Kinded[float] = field(
        default_factory=lambda: Kinded[float](infantry=0, lancers=0, marksmen=0)
    )
