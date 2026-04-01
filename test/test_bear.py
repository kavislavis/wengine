import math

from src.base import (
    Kinded,
    Army,
    BaseStats,
)
from src.fight import Fighter
from src.fights.bear import bear_fight
from src.heroes.gen1.jessie import Jessie
from src.troops import MarksmenT6, MarksmenT1


def test_bear_dmg1():
    def create_attacker() -> Fighter:
        return Fighter(
            army=Army(
                infantry={},
                lancers={},
                marksmen={MarksmenT6: 7000},
            ),
            bonus_score=Kinded[BaseStats](
                infantry=BaseStats(63.3, 80.1, 18.3, 31.3),
                lancers=BaseStats(124.0, 124.0, 26.0, 18.3),
                marksmen=BaseStats(87.4, 70.1, 30.9, 25.1),
            ),
            heroes=(None, Jessie(s1_lvl=3), None),
        )

    kills = bear_fight(create_attacker=create_attacker)
    assert math.ceil(kills) == 21458

def test_bear_dmg2():
    def create_attacker() -> Fighter:
        return Fighter(
            army=Army(
                infantry={},
                lancers={},
                marksmen={MarksmenT1: 1000},
            ),
            bonus_score=Kinded[BaseStats](
                infantry=BaseStats(63.3, 80.1, 18.3, 31.3),
                lancers=BaseStats(124.0, 124.0, 26.0, 18.3),
                marksmen=BaseStats(87.4, 70.1, 30.9, 25.1),
            ),
            heroes=(None, Jessie(s1_lvl=3), None),
        )

    kills = bear_fight(create_attacker=create_attacker)
    assert math.ceil(kills) == 939
