import math

from src.base import (
    Kinded,
    Army,
    BaseStats,
)
from src.fight import Fighter
from src.fights.pvp import pvp_fight
from src.heroes.gen1.jessie import Jessie
from src.heroes.gen1.ling import Ling
from src.heroes.gen1.lumak import Lumak
from src.heroes.gen1.patrick import Patrick
from src.heroes.gen1.seo import Seo
from src.heroes.gen1.sergey import Sergey
from src.troops import (
    InfantryT1,
    MarksmenT6,
    LancersT9,
    MarksmenT9,
)


def test_sergey():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 4000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(63.3, 80.1, 18.3, 31.3),
            lancers=BaseStats(63.3, 63.3, 23.4, 18.3),
            marksmen=BaseStats(87.4, 70.1, 30.9, 25.1),
        ),
        heroes=(None, None, None),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT9: 10_000},
            marksmen={MarksmenT9: 70_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(225.9, 250.3, 116.9, 216.5),
            lancers=BaseStats(132.8, 123.9, 109.5, 104.6),
            marksmen=BaseStats(169.8, 142.1, 141.7, 114.5),
        ),
        heroes=(Sergey(s1_lvl=4, s2_lvl=3), None, None),
    )

    report = pvp_fight(attacker, defender)
    assert math.ceil(report.left_defender.infantry) == 62


def test_sergey_lumak():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 3680},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(63.3, 80.1, 18.3, 31.3),
            lancers=BaseStats(63.3, 63.3, 23.4, 18.3),
            marksmen=BaseStats(87.4, 70.1, 30.9, 25.1),
        ),
        heroes=(None, None, None),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT9: 10_000},
            marksmen={MarksmenT9: 70_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(225.9, 250.3, 116.9, 216.5),
            lancers=BaseStats(132.8, 123.9, 109.5, 104.6),
            marksmen=BaseStats(169.8, 142.1, 141.7, 114.5),
        ),
        heroes=(Sergey(s1_lvl=4, s2_lvl=3), Lumak(s1_lvl=3), None),
    )

    report = pvp_fight(attacker, defender)
    assert math.ceil(report.left_defender.infantry) == 69


def test_sergey_patrick():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 3680},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(63.3, 80.1, 18.3, 31.3),
            lancers=BaseStats(63.3, 63.3, 23.4, 18.3),
            marksmen=BaseStats(87.4, 70.1, 30.9, 25.1),
        ),
        heroes=(None, None, None),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT9: 10_000},
            marksmen={MarksmenT9: 70_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(225.9, 250.3, 116.9, 216.5),
            lancers=BaseStats(132.8, 123.9, 109.5, 104.6),
            marksmen=BaseStats(169.8, 142.1, 141.7, 114.5),
        ),
        heroes=(Sergey(s1_lvl=4, s2_lvl=3), Patrick(s1_lvl=4, s2_lvl=3), None),
    )

    report = pvp_fight(attacker, defender)
    assert math.ceil(report.left_defender.infantry) == 71


def test_sergey_jessie_1():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 3680},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(63.3, 80.1, 18.3, 31.3),
            lancers=BaseStats(63.3, 63.3, 23.4, 18.3),
            marksmen=BaseStats(87.4, 70.1, 30.9, 25.1),
        ),
        heroes=(None, None, None),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT9: 10_000},
            marksmen={MarksmenT9: 70_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(225.9, 250.3, 116.9, 216.5),
            lancers=BaseStats(132.8, 123.9, 109.5, 104.6),
            marksmen=BaseStats(169.8, 142.1, 141.7, 114.5),
        ),
        heroes=(Sergey(s1_lvl=4, s2_lvl=3), Jessie(s1_lvl=5, s2_lvl=5), None),
    )

    report = pvp_fight(attacker, defender)

    # If Jessie S2 were HEALTH, the number of survivors would be 70.64, not 69.70,
    # so it at least adds with some of the Sergey skills
    assert math.ceil(report.left_defender.infantry) == 70


def test_sergey_jessie_2():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 3650},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(63.3, 80.1, 18.3, 31.3),
            lancers=BaseStats(63.3, 63.3, 23.4, 18.3),
            marksmen=BaseStats(87.4, 70.1, 30.9, 25.1),
        ),
        heroes=(None, None, None),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT9: 10_000},
            marksmen={MarksmenT9: 70_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(225.9, 250.3, 116.9, 216.5),
            lancers=BaseStats(132.8, 123.9, 109.5, 104.6),
            marksmen=BaseStats(169.8, 142.1, 141.7, 114.5),
        ),
        heroes=(Sergey(s1_lvl=4, s2_lvl=3), Jessie(s1_lvl=5, s2_lvl=5), None),
    )

    # If Jessie S2 were DEFENSE, the number of survivors would be 70.1, and not 69.94,
    # so the only option is to add with with Sergey's S1 DAMAGE_TAKEN_DOWN
    report = pvp_fight(attacker, defender)
    assert math.ceil(report.left_defender.infantry) == 70


def test_seo_patrick():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 989},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(138.3, 121.1, 30.9, 25.1),
        ),
        heroes=(None, Patrick(s1_lvl=1, s2_lvl=1), Seo(s1_lvl=3)),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT9: 10_000},
            marksmen={MarksmenT9: 70_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(128.7, 153.1, 116.9, 131.2),
            lancers=BaseStats(132.8, 123.9, 109.5, 104.6),
            marksmen=BaseStats(169.8, 142.1, 141.7, 114.5),
        ),
        heroes=(None, None, None),
    )

    report = pvp_fight(attacker, defender)
    # If they multiplied it would be 64
    assert math.ceil(report.left_defender.infantry) == 65


def test_sergey_ling_1():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 3570},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(87.4, 70.1, 30.9, 25.1),
        ),
        heroes=(None, None, None),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT9: 10_000},
            marksmen={MarksmenT9: 70_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(225.9, 250.3, 122.9, 216.5),
            lancers=BaseStats(177.3, 168.4, 109.5, 104.6),
            marksmen=BaseStats(169.8, 142.1, 141.7, 114.5),
        ),
        heroes=(Sergey(s1_lvl=4, s2_lvl=3), Ling(s1_lvl=3), None),
    )

    report = pvp_fight(attacker, defender)
    # If Ling multiplied with both Sergey S1 & S2, the number of survivors would
    # be 69.23 = 70, and not 68.87
    assert math.ceil(report.left_defender.infantry) == 69


def test_sergey_ling_2():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 3550},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(87.4, 70.1, 30.9, 25.1),
        ),
        heroes=(None, None, None),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT9: 10_000},
            marksmen={MarksmenT9: 70_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(225.9, 250.3, 122.9, 216.5),
            lancers=BaseStats(177.3, 168.4, 109.5, 104.6),
            marksmen=BaseStats(169.8, 142.1, 141.7, 114.5),
        ),
        heroes=(Sergey(s1_lvl=4, s2_lvl=3), Ling(s1_lvl=3), None),
    )

    report = pvp_fight(attacker, defender)
    # If Ling multiplied with both Sergey S1, the number of survivors would be
    # 68.93 and not 69.04
    assert math.ceil(report.left_defender.infantry) == 70
