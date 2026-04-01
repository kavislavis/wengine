from src.base import (
    Kinded,
    Army,
    BaseStats,
)
from src.fight import Fighter
from src.fights.pvp import pvp_fight
from src.heroes.gen1.sergey import Sergey
from src.troops import (
    InfantryT1,
    MarksmenT6,
    LancersT9,
    MarksmenT9,
)


def main():
    # Still dry vs Dal
    attacker = Fighter(
        army=Army(
            infantry={
                # InfantryT1: 1,
            },
            lancers={
                # LancersT6: 1000,
            },
            marksmen={
                MarksmenT6: 2000,
            },
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(63.3, 80.1, 18.3, 31.3),
            lancers=BaseStats(63.3, 63.3, 23.4, 18.3),
            marksmen=BaseStats(87.4, 70.1, 30.9, 25.1),
        ),
        heroes=(None, None, None),
    )

    # Dal
    defender = Fighter(
        army=Army(
            infantry={
                InfantryT1: 100,
            },
            lancers={
                LancersT9: 10_000,
            },
            marksmen={
                MarksmenT9: 70_000,
            },
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(225.9, 250.3, 116.9, 131.2),
            lancers=BaseStats(132.8, 123.9, 109.5, 104.6),
            marksmen=BaseStats(169.8, 142.1, 141.7, 114.5),
        ),
        heroes=(Sergey(s1_lvl=4, s2_lvl=3), None, None),
    )

    pvp_fight(attacker, defender)


if __name__ == "__main__":
    main()
