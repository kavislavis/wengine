import math
from typing import Optional

from src.base import (
    Kinded,
    BaseStats,
    FightMode, TroopKind,
)
from src.fighter import Fighter, Army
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
from src.heroes.gen2.alonso import Alonso
from src.heroes.gen2.flint import Flint
from src.heroes.gen2.philly import Philly
from src.heroes.gen3.greg import Greg
from src.heroes.gen3.logan import Logan
from src.heroes.gen3.mia import Mia, MiaS1
from src.heroes.gen4.ahmose import Ahmose
from src.heroes.gen4.lynn import Lynn
from src.skills import SkillRng, Skill, GetPreferredTargetData
from src.troop_skills import MarksmenT7Skill, LancersT7Skill
from src.troops import (
    InfantryT1,
    MarksmenT6,
    LancersT9,
    MarksmenT9,
    LancersT8,
    MarksmenT8,
    LancersT6,
    InfantryT9,
    InfantryT8,
    LancersT1,
    MarksmenT1,
)


class TestRng(SkillRng):
    def __init__(self, result: float):
        self.result = result

    def random(self) -> float:
        return self.result


_false_rng = TestRng(1)
_true_rng = TestRng(0)


def set_valley_rng(fighter: Fighter, rng: SkillRng):
    volley: Optional[Skill] = None
    for skill in fighter.skills.skills:
        if isinstance(skill, MarksmenT7Skill):
            volley = skill
            break

    assert volley is not None

    volley._rng = rng


def set_ambusher_rng(fighter: Fighter, rng: SkillRng):
    volley: Optional[Skill] = None
    for skill in fighter.skills.skills:
        if isinstance(skill, LancersT7Skill):
            volley = skill
            break

    assert volley is not None

    volley._rng = rng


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
    assert math.ceil(report.left_defender.infantry) == 82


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


def test_jero_jasser():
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


def test_philly_bahiti():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 1010},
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
            infantry=BaseStats(135.5, 157.8, 123.2, 141.4),
            lancers=BaseStats(229.8, 204.9, 134.2, 110.9),
            marksmen=BaseStats(284.4, 250.3, 239.4, 126.0),
        ),
        heroes=(None, Philly(s1_lvl=3, s3_lvl=3, s3_rng=_true_rng), Bahiti(s1_lvl=4)),
    )

    report = pvp_fight(attacker, defender)
    # Philly S3 & Bahiti S1 add (84.663) and not multiply (85.151)
    assert math.ceil(report.left_defender.infantry) == 85


def test_alonso_lumak():
    attacker = Fighter(
        army=Army(
            infantry={InfantryT8: 13},
            lancers={},
            marksmen={MarksmenT6: 88},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(96.949, 78.6, 27.149, 25.1),
        ),
        heroes=(None, None, None),
    )

    defender = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 2000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(135.5, 157.8, 123.2, 141.4),
            lancers=BaseStats(210.9, 186.0, 134.2, 110.9),
            marksmen=BaseStats(257.3, 223.2, 151.9, 120.7),
        ),
        heroes=(None, Lumak(s1_lvl=3), Alonso(s2_lvl=2, s2_rng=_true_rng)),
    )

    report = pvp_fight(attacker, defender)
    # Alonso S2 & Lumak S1 add (1996.9833) and not multiply (1997.007)
    assert report.total_rounds == 2
    assert math.ceil(report.left_defender.marksmen) == 1997


def test_flint():
    attacker = Fighter(
        army=Army(
            infantry={InfantryT1: 91},
            lancers={},
            marksmen={},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(190.8, 215.2, 123.2, 141.4),
            lancers=BaseStats(),
            marksmen=BaseStats(),
        ),
        heroes=(Flint(s1_lvl=1, s2_lvl=1), None, None),
    )

    defender = Fighter(
        army=Army(
            infantry={},
            lancers={LancersT1: 1000},
            marksmen={MarksmenT8: 25000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(64.3, 63.3, 19.8, 18.3),
            marksmen=BaseStats(154.3, 136.0, 60.7, 27.7),
        ),
        heroes=(None, None, Seo(s1_lvl=3)),
    )

    set_valley_rng(defender, _false_rng)

    report = pvp_fight(attacker, defender)
    # Flint S1 & Infantry T1 skill multiply (993.946) and not add (994.038)
    assert math.ceil(report.left_defender.lancers) == 994


def test_logan_ling():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 1026},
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
            infantry=BaseStats(225.7, 250.1, 123.2, 141.4),
            lancers=BaseStats(198.0, 173.1, 134.2, 110.9),
            marksmen=BaseStats(181.0, 146.8, 151.9, 120.7),
        ),
        heroes=(Logan(s1_lvl=2, s2_lvl=2, s3_lvl=1), Ling(s1_lvl=3), None),
    )

    report = pvp_fight(attacker, defender)
    # Logan S1 & Ling S1 add (86.965) and not multiply (87.069)
    assert math.ceil(report.left_defender.infantry) == 87


def test_logan_bahiti():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 980},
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
            infantry=BaseStats(225.7, 250.1, 123.2, 141.4),
            lancers=BaseStats(198.0, 173.1, 134.2, 110.9),
            marksmen=BaseStats(181.0, 146.8, 151.9, 120.7),
        ),
        heroes=(Logan(s1_lvl=2, s2_lvl=2, s3_lvl=1), None, Bahiti(s1_lvl=4)),
    )

    report = pvp_fight(attacker, defender)
    # Logan S2 & Bahiti S1 add (87.939) and not multiply (88.062)
    assert math.ceil(report.left_defender.infantry) == 88


def test_greg_flint():
    attacker = Fighter(
        army=Army(
            infantry={InfantryT1: 77},
            lancers={},
            marksmen={},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(190.8, 215.2, 123.2, 141.4),
            lancers=BaseStats(),
            marksmen=BaseStats(),
        ),
        heroes=(Flint(s1_lvl=2, s2_lvl=1), None, Greg(s1_lvl=2, s1_rng=_true_rng)),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT8: 20_000},
            marksmen={MarksmenT8: 25_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(103.3, 119.0, 18.3, 31.3),
            lancers=BaseStats(64.3, 63.3, 19.8, 18.3),
            marksmen=BaseStats(154.3, 136.0, 60.7, 27.7),
        ),
        heroes=(None, None, Seo(s1_lvl=3)),
    )

    report = pvp_fight(attacker, defender)
    # Greg S1 & Flint S1 add (99.014) and not multiply (98.965)
    assert math.ceil(report.left_defender.infantry) == 100


def test_mia():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 400},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(181.0, 146.8, 151.9, 120.7),
        ),
        heroes=(
            None,
            Mia(
                s1_lvl=4,
                s2_lvl=4,
                s3_lvl=4,
                s1_rng=_true_rng,
                s2_rng=_false_rng,
                s3_rng=_false_rng,
            ),
            None,
        ),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT8: 20_000},
            marksmen={MarksmenT8: 25_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(103.3, 119.0, 18.3, 31.3),
            lancers=BaseStats(64.3, 63.3, 23.4, 18.3),
            marksmen=BaseStats(154.3, 136.0, 65.5, 27.7),
        ),
        heroes=(None, None, Seo(s1_lvl=3)),
    )

    set_valley_rng(defender, _false_rng)

    report = pvp_fight(attacker, defender)
    # Nothing gets proven here, just a test for Mia S1 working correctly
    assert math.ceil(report.left_defender.infantry) == 2


def test_ahmose_1():
    attacker = Fighter(
        army=Army(
            infantry={InfantryT9: 100},
            lancers={},
            marksmen={MarksmenT6: 100},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(180.2, 204.5, 129.2, 147.4),
            lancers=BaseStats(),
            marksmen=BaseStats(181.0, 146.8, 151.9, 120.7),
        ),
        heroes=(Ahmose(s1_lvl=1), None, None),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT8: 1000},
            lancers={},
            marksmen={MarksmenT6: 1000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(64.3, 80.1, 18.3, 31.3),
            lancers=BaseStats(),
            marksmen=BaseStats(96.9, 78.6, 30.9, 25.1),
        ),
        heroes=(None, None, None),
    )

    report = pvp_fight(attacker, defender)
    assert math.ceil(report.left_defender.infantry) == 643


def test_ahmose_2():
    attacker = Fighter(
        army=Army(
            infantry={InfantryT9: 1},
            lancers={},
            marksmen={},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(180.2, 204.5, 129.2, 147.4),
            lancers=BaseStats(),
            marksmen=BaseStats(181.0, 146.8, 151.9, 120.7),
        ),
        heroes=(Ahmose(s1_lvl=1), None, None),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT8: 1000},
            lancers={},
            marksmen={MarksmenT6: 1000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(64.3, 80.1, 18.3, 31.3),
            lancers=BaseStats(),
            marksmen=BaseStats(96.9, 78.6, 30.9, 25.1),
        ),
        heroes=(None, None, None),
    )

    report = pvp_fight(attacker, defender)

    # There are two ways Ahmose S1 can be implemented:
    # 1. Applying it every 5th attack
    # 2. Applying it every 4th attack, but the next attack after pause doesn't count
    # This ensures it's the latter
    assert attacker.heroes[0].skills[0].activations() == 2


def test_lynn_jessie():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 42},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(298.6, 264.5, 151.9, 120.7),
        ),
        heroes=(
            None,
            Jessie(s1_lvl=5, s2_lvl=5),
            Lynn(s1_lvl=2, s2_lvl=2, s3_lvl=2, s1_rng=_true_rng),
        ),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT8: 20_000},
            marksmen={MarksmenT8: 25_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(64.3, 80.1, 18.3, 31.3),
            lancers=BaseStats(109.9, 108.9, 23.4, 18.3),
            marksmen=BaseStats(154.3, 136.0, 70.9, 27.7),
        ),
        heroes=(None, None, Seo(s1_lvl=3)),
    )

    report = pvp_fight(attacker, defender)
    # Lynn S1 & Jessie S1 add (85.341) and not multiply (84.836)
    assert math.ceil(report.left_defender.infantry) == 86


def test_lynn():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT6: 3500},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(298.6, 264.5, 151.9, 120.7),
        ),
        heroes=(None, None, Lynn(s1_lvl=2, s2_lvl=2, s3_lvl=2, s1_rng=_true_rng)),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT8: 20_000},
            marksmen={MarksmenT8: 25_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(64.3, 80.1, 18.3, 31.3),
            lancers=BaseStats(109.9, 108.9, 23.4, 18.3),
            marksmen=BaseStats(154.3, 136.0, 70.9, 27.7),
        ),
        heroes=(None, None, Seo(s1_lvl=3)),
    )

    report = pvp_fight(attacker, defender)
    assert attacker.heroes[2].skills[2].activations() == 2


def test_volley_1():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            # marksmen={MarksmenT8: 14},
            marksmen={MarksmenT8: 27},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(96.9, 78.6, 30.9, 25.1),
        ),
        heroes=(None, Mia(s2_lvl=2, s2_rng=_true_rng), None),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT9: 10_000},
            marksmen={MarksmenT9: 70_000},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(133.5, 157.8, 129.2, 147.4),
            lancers=BaseStats(210.7, 185.8, 146.2, 122.9),
            marksmen=BaseStats(247.4, 213.3, 151.9, 120.7),
        ),
        heroes=(None, None, Seo(s1_lvl=3)),
    )

    volley: Optional[MarksmenT7Skill] = None
    for skill in attacker.skills.skills:
        if isinstance(skill, MarksmenT7Skill):
            volley = skill
            break

    assert volley is not None

    volley._rng = _true_rng
    report = pvp_fight(attacker, defender)

    # Volley doesn't increase skill damage like lethality/attack/damage_dealt up
    # would (97.933), instead it's either TROOP DAMAGE or NORMAL DAMAGE
    # (98.027 or 98.106)
    assert math.ceil(report.left_defender.infantry) == 99


def test_volley2():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={},
            marksmen={MarksmenT8: 16},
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
            infantry=BaseStats(133.5, 157.8, 129.2, 147.4),
            lancers=BaseStats(210.7, 185.8, 146.2, 122.9),
            marksmen=BaseStats(247.4, 213.3, 151.9, 120.7),
        ),
        heroes=(None, None, Seo(s1_lvl=3)),
    )

    set_valley_rng(attacker, _true_rng)
    report = pvp_fight(attacker, defender)

    # Volley multiplies with mm t1 skill (98.979) and not add (99.026)
    assert math.ceil(report.left_defender.infantry) == 99


def test_ambusher():
    attacker = Fighter(
        army=Army(
            infantry={},
            lancers={LancersT8: 100},
            marksmen={},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(100, 100, 100, 100),
        ),
        heroes=(None, None, None),
    )

    defender = Fighter(
        army=Army(
            infantry={InfantryT1: 100},
            lancers={LancersT9: 10_000},
            marksmen={MarksmenT1: 100},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(100, 100, 100, 100),
            lancers=BaseStats(100, 100, 100, 100),
            marksmen=BaseStats(100, 100, 100, 100),
        ),
        heroes=(None, None, Seo(s1_lvl=3)),
    )

    set_ambusher_rng(attacker, _true_rng)
    report = pvp_fight(attacker, defender)

    assert defender.infantry_left() == 100
    assert defender.marksmen_left() < 100


def test_ambusher_converging():
    def create_attacker():
        return Fighter(
            army=Army(
                infantry={},
                lancers={LancersT8: 100},
                marksmen={},
            ),
            bonus_score=Kinded[BaseStats](
                infantry=BaseStats(),
                lancers=BaseStats(),
                marksmen=BaseStats(100, 100, 100, 100),
            ),
            heroes=(None, None, None),
        )

    def create_defender():
        return Fighter(
            army=Army(
                infantry={InfantryT1: 100},
                lancers={LancersT6: 20_000},
                marksmen={MarksmenT1: 100},
            ),
            bonus_score=Kinded[BaseStats](
                infantry=BaseStats(100, 100, 100, 100),
                lancers=BaseStats(100, 100, 100, 100),
                marksmen=BaseStats(100, 100, 100, 100),
            ),
            heroes=(None, None, None),
        )

    # Frontline
    attacker = create_attacker()
    set_ambusher_rng(attacker, _false_rng)
    report = pvp_fight(attacker, create_defender(), mode=FightMode.NORMAL)

    left_inf_frontline = report.left_defender.infantry
    left_mm_frontline = report.left_defender.marksmen

    # Ambusher
    attacker = create_attacker()
    set_ambusher_rng(attacker, _true_rng)
    report = pvp_fight(attacker, create_defender(), mode=FightMode.NORMAL)

    left_inf_ambush = report.left_defender.infantry
    left_mm_ambush = report.left_defender.marksmen

    # Converge
    attacker = create_attacker()
    set_ambusher_rng(attacker, _true_rng)
    report = pvp_fight(attacker, create_defender(), mode=FightMode.CONVERGE)
    left_inf_converged = report.left_defender.infantry
    left_mm_converged = report.left_defender.marksmen

    assert left_inf_ambush > left_inf_converged > left_inf_frontline
    assert left_mm_frontline > left_mm_converged > left_mm_ambush

