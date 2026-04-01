import math

from src.base import BaseStats, Kinded
from src.fighter import Army, Fighter
from src.fights.bear import bear_fight
from src.heroes.gen1.jero import Jero
from src.heroes.gen1.jessie import Jessie
from src.heroes.gen2.flint import Flint
from src.troops import MarksmenT6, MarksmenT1, InfantryT8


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


def test_bear_jero():
    def create_attacker() -> Fighter:
        return Fighter(
            army=Army(
                infantry={},
                lancers={},
                marksmen={MarksmenT6: 10_000},
            ),
            bonus_score=Kinded[BaseStats](
                infantry=BaseStats(215.5, 239.9, 123.0, 137.3),
                lancers=BaseStats(136.8, 127.9, 115.5, 110.7),
                marksmen=BaseStats(173.83, 146.2, 147.74, 120.5),
            ),
            heroes=(Jero(s1_lvl=3, s2_lvl=2, s3_lvl=2), None, None),
        )

    kills = bear_fight(create_attacker=create_attacker)
    # Jero S3 multiplies with S1 & S2
    assert math.ceil(kills) == 81762


def test_bear_jero_flint():
    def create_attacker() -> Fighter:
        return Fighter(
            army=Army(
                infantry={InfantryT8: 20_000},
                lancers={},
                marksmen={},
            ),
            bonus_score=Kinded[BaseStats](
                infantry=BaseStats(216.17, 240.5, 129.19, 147.4),
                lancers=BaseStats(136.8, 127.9, 115.5, 110.7),
                marksmen=BaseStats(173.83, 146.2, 147.74, 120.5),
            ),
            heroes=(Jero(s1_lvl=3, s2_lvl=2, s3_lvl=2), None, None),
            joiners=(Flint(s1_lvl=1), None, None, None),
        )

    kills = bear_fight(create_attacker=create_attacker)
    # Jero S3 adds with Flint S1
    assert math.ceil(kills) == 46532
