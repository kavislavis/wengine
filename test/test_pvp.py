import math

from src.base import (
    Kinded,
    Army,
    BaseStats,
    SkillRng,
)
from src.fight import Fighter
from src.fights.pvp import pvp_fight
from src.heroes.gen1.bahiti import Bahiti
from src.heroes.gen1.jasser import Jasser
from src.heroes.gen1.jero import Jero
from src.heroes.gen1.jessie import Jessie
from src.heroes.gen1.ling import Ling
from src.heroes.gen1.lumak import Lumak
from src.heroes.gen1.molly import Molly
from src.heroes.gen1.natalia import Natalia
from src.heroes.gen1.patrick import Patrick
from src.heroes.gen1.seo import Seo
from src.heroes.gen1.sergey import Sergey
from src.heroes.gen1.zinman import Zinman
from src.troops import (
    InfantryT1,
    MarksmenT6,
    LancersT9,
    MarksmenT9,
    LancersT8,
    MarksmenT8,
    LancersT6,
    InfantryT9,
)


class TestRng(SkillRng):
    def __init__(self, result: float):
        self.result = result

    def random(self) -> float:
        return self.result


_false_rng = TestRng(1)
_true_rng = TestRng(0)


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


def test_molly():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 100},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(169.8, 142.1, 141.7, 114.5),
        ),
        heroes=(
            None,
            Molly(s2_lvl=3, s3_lvl=3, s2_rng=_true_rng),
            None,
        ),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT8: 18_000},
            marksmen={MarksmenT8: 23_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(102.3, 119.0, 23.6, 36.6),
            lancers=BaseStats(108.9, 108.9, 23.4, 18.3),
            marksmen=BaseStats(153.3, 136.0, 65.5, 27.7),
        ),
        heroes=(None, None, None),
    )

    report = pvp_fight(attacker, defender)
    # Molly S2 & S3 multiply. If they added this would be 83
    assert math.ceil(report.left_defender.infantry) == 82


def test_molly_seo():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 100},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(224.0, 196.3, 141.7, 114.5),
        ),
        heroes=(
            None,
            Molly(s2_lvl=3, s3_lvl=3, s2_rng=_true_rng),
            Seo(s1_lvl=3),
        ),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT8: 18_000},
            marksmen={MarksmenT8: 23_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(102.3, 119.0, 23.6, 36.6),
            lancers=BaseStats(108.9, 108.9, 23.4, 18.3),
            marksmen=BaseStats(153.3, 136.0, 65.5, 27.7),
        ),
        heroes=(None, None, None),
    )

    report = pvp_fight(attacker, defender)
    # Molly S2 & Seo S1 multiply. If they added this would be 76
    assert math.ceil(report.left_defender.infantry) == 75


def test_molly_jasser():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 100},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(230.4, 202.8, 144.3, 114.5),
        ),
        heroes=(None, Molly(s3_lvl=3), Jasser(s1_lvl=3)),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT8: 18_000},
            marksmen={MarksmenT8: 23_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(102.3, 119.0, 23.6, 36.6),
            lancers=BaseStats(108.9, 108.9, 23.4, 18.3),
            marksmen=BaseStats(153.3, 136.0, 65.5, 27.7),
        ),
        heroes=(None, None, None),
    )

    report = pvp_fight(attacker, defender)
    # Molly S3 adds with Jasser S1. If they multiplied this would be 79.77, not 80.12
    assert math.ceil(report.left_defender.infantry) == 81


def test_molly_bahiti():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 1010},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(95.9, 78.6, 30.9, 25.1),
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
            infantry=BaseStats(128.8, 153.1, 116.9, 131.2),
            lancers=BaseStats(253.5, 244.6, 117.1, 115.0),
            marksmen=BaseStats(273.2, 245.6, 229.2, 119.8),
        ),
        heroes=(None, Molly(s1_lvl=3, s1_rng=_true_rng), Bahiti(s1_lvl=4)),
    )

    report = pvp_fight(attacker, defender)
    # Molly S1 adds with Bahiti S1. Multiplication would leave 83.35 survivors, not 82.8
    assert math.ceil(report.left_defender.infantry) == 83


def test_jero_jessie():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 75},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(230.5, 202.8, 144.4, 114.5),
        ),
        heroes=(
            Jero(s1_lvl=1),
            None,
            Jasser(s1_lvl=3),
        ),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT8: 18_000},
            marksmen={MarksmenT8: 23_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(102.3, 119.0, 23.6, 36.6),
            lancers=BaseStats(108.9, 108.9, 23.4, 18.3),
            marksmen=BaseStats(153.3, 136.0, 65.5, 27.7),
        ),
        heroes=(None, None, None),
    )

    report = pvp_fight(attacker, defender)
    # Jero S1 & Jessie S1 add (86.04) and not multiply (85.95)
    assert math.ceil(report.left_defender.infantry) == 87


def test_jero_seo():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 76},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(224.0, 196.4, 144.7, 117.5),
        ),
        heroes=(
            Jero(s1_lvl=2, s2_lvl=2),
            None,
            Seo(s1_lvl=3),
        ),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT8: 18_000},
            marksmen={MarksmenT8: 23_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(102.3, 119.0, 23.6, 36.6),
            lancers=BaseStats(108.9, 108.9, 23.4, 18.3),
            marksmen=BaseStats(153.3, 136.0, 65.5, 27.7),
        ),
        heroes=(None, None, None),
    )

    report = pvp_fight(attacker, defender)
    # Jero S2 & Seo S1 add (84.09) and not multiply (83.90)
    assert math.ceil(report.left_defender.infantry) == 85


def test_zinman_lumak():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 1989},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(96.9, 78.6, 30.9, 25.1),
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
            infantry=BaseStats(128.8, 153.2, 123.0, 137.3),
            lancers=BaseStats(190.2, 181.3, 115.5, 110.7),
            marksmen=BaseStats(211.1, 183.4, 147.7, 120.5),
        ),
        heroes=(None, Lumak(s1_lvl=3), Zinman(s1_lvl=2)),
    )

    report = pvp_fight(attacker, defender)
    # Zinman S1 & Lumak S1 multiply (60.07) and not add (59.91)
    assert math.ceil(report.left_defender.infantry) == 61


def test_zinman_ling():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 1989},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(96.9, 78.6, 30.9, 25.1),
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
            infantry=BaseStats(128.8, 153.2, 123.0, 137.3),
            lancers=BaseStats(190.2, 181.3, 115.5, 110.7),
            marksmen=BaseStats(211.1, 183.4, 147.7, 120.5),
        ),
        heroes=(None, Ling(s1_lvl=3), Zinman(s1_lvl=2)),
    )

    report = pvp_fight(attacker, defender)
    # Zinman S1 & Ling S1 multiply (60.07) and not add (59.91)
    assert math.ceil(report.left_defender.infantry) == 61


def test_zinman_jessie():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 1970},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(96.9, 78.6, 30.9, 25.1),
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
            infantry=BaseStats(128.8, 153.2, 123.0, 137.3),
            lancers=BaseStats(190.2, 181.3, 115.5, 110.7),
            marksmen=BaseStats(211.1, 183.4, 147.7, 120.5),
        ),
        heroes=(None, Jessie(s2_lvl=5), Zinman(s1_lvl=2)),
    )

    report = pvp_fight(attacker, defender)
    # Zinman S1 & Jessie S2 multiply (63.07) and not add (62.83)
    assert math.ceil(report.left_defender.infantry) == 64


def test_zinman():
    # 91.396 vs 91.426
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={LancersT6: 4654},
            marksmen={},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(63.3, 63.3, 23.4, 18.3),
            marksmen=BaseStats(),
        ),
        heroes=(None, None, None),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT9: 100},
            lancers={LancersT9: 10_000},
            marksmen={MarksmenT9: 70_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(128.8, 153.2, 123.0, 137.3),
            lancers=BaseStats(190.2, 181.3, 115.5, 110.7),
            marksmen=BaseStats(211.1, 183.4, 147.7, 120.5),
        ),
        heroes=(None, None, Zinman(s1_lvl=2)),
    )

    report = pvp_fight(attacker, defender)
    # Zinman S1 & troop defense multiply (92.019) and not add (91.991)
    assert math.ceil(report.left_defender.infantry) == 93

def test_zinman_patrick():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 1967},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(96.9, 78.6, 30.9, 25.1),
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
            infantry=BaseStats(128.8, 153.2, 123.0, 137.3),
            lancers=BaseStats(230.0, 221.1, 115.5, 110.7),
            marksmen=BaseStats(211.1, 183.4, 147.7, 120.5),
        ),
        heroes=(None, Patrick(s1_lvl=4), Zinman(s1_lvl=2)),
    )

    report = pvp_fight(attacker, defender)
    # Zinman S1 & Patrick S1 add (62.909) and not multiply (63.147)
    assert math.ceil(report.left_defender.infantry) == 63

def test_nat_bahiti():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 2000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(96.9, 78.6, 30.9, 25.1),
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
            infantry=BaseStats(154.1, 178.4, 123.0, 137.3),
            lancers=BaseStats(230.0, 221.1, 115.5, 110.7),
            marksmen=BaseStats(211.1, 183.4, 147.7, 120.5),
        ),
        heroes=(Natalia(s1_lvl=1, s1_rng=_true_rng), None, Bahiti(s1_lvl=4)),
    )

    report = pvp_fight(attacker, defender)
    # Nat S1 & Bahiti S1 add (64.878) and not multiply (65.318)
    assert math.ceil(report.left_defender.infantry) == 65


def test_nat_seo():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 103},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(226.0, 198.4, 147.7, 120.5),
        ),
        heroes=(
            Natalia(s2_lvl=2),
            None,
            Seo(s1_lvl=3),
        ),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT8: 18_000},
            marksmen={MarksmenT8: 23_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(64.3, 80.1, 18.3, 31.3),
            lancers=BaseStats(109.9, 108.9, 23.4, 18.3),
            marksmen=BaseStats(154.3, 136.0, 65.5, 27.7),
        ),
        heroes=(None, None, None),
    )

    report = pvp_fight(attacker, defender)
    # Nat S2 & Seo S1 add (75.077) and not multiply (74.778)
    assert math.ceil(report.left_defender.infantry) == 76

def test_nat_jasser():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 72},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(234.5, 206.8, 150.4, 120.5),
        ),
        heroes=(
            Natalia(s2_lvl=2, s3_lvl=2),
            None,
            Jasser(s1_lvl=3),
        ),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT8: 18_000},
            marksmen={MarksmenT8: 23_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(64.3, 80.1, 18.3, 31.3),
            lancers=BaseStats(109.9, 108.9, 23.4, 18.3),
            marksmen=BaseStats(153.3, 136.0, 65.5, 27.7),
        ),
        heroes=(None, None, None),
    )

    report = pvp_fight(attacker, defender)
    # Nat S3 & Jasser S1 add (80.122) and not multiply (79.883)
    assert math.ceil(report.left_defender.infantry) == 81
