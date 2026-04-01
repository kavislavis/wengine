from src.base import (
    Kinded,
    Army,
    BaseStats,
)
from src.fight import Fighter
from src.fights.pvp import pvp_fight
from src.heroes.gen1.lumak import Lumak
from src.heroes.gen1.patrick import Patrick
from src.troops import InfantryT1, MarksmenT1


def main():
    attacker = Fighter(
        army=Army(
            infantry={
                # InfantryT1: 1,
            },
            lancers={
                # LancersT1: 200,
            },
            marksmen={
                MarksmenT1: 3000,
            },
        ),
        bonus_score=Kinded[BaseStats](
            # Nothing
            infantry=BaseStats(10, 10, 10, 10),
            lancers=BaseStats(10, 10, 10, 10),
            marksmen=BaseStats(10, 10, 10, 10),
            # # Seo/Jasser
            # infantry=StatMultipliers(10, 10, 10, 10),
            # lancers=StatMultipliers(10, 10, 10, 10),
            # marksmen=StatMultipliers(27.675, 27.675, 10, 10),
            #
            # # Sonya
            # infantry=StatMultipliers(10, 10, 10, 10),
            # lancers=StatMultipliers(108.5, 108.5, 108.5, 108.5),
            # marksmen=StatMultipliers(10, 10, 10, 10),
            #
            # # Sonya + Jasser
            # infantry=BaseStats(10, 10, 10, 10),
            # lancers=BaseStats(108.5, 108.5, 108.5, 108.5),
            # marksmen=BaseStats(27.675, 27.675, 10, 10),
            # # Reina + Jasser
            # infantry=BaseStats(10, 10, 10, 10),
            # lancers=BaseStats(56.71, 56.71, 10, 10),
            # marksmen=BaseStats(27.675, 27.675, 10, 10),
        ),
        # heroes=(
        #     None,
        #     Reina(),
        #     Seo(),
        #     # Jasser(),
        # ),
        heroes=(None, None, None),
    )

    # return
    defender = Fighter(
        army=Army(
            infantry={
                InfantryT1: 5000,
            },
            lancers={
                # LancersT1: 400,
            },
            marksmen={
                # MarksmenT1: 600,
            },
        ),
        bonus_score=Kinded[BaseStats](
            # Nothing
            infantry=BaseStats(10, 10, 10, 10),
            lancers=BaseStats(10, 10, 10, 10),
            marksmen=BaseStats(10, 10, 10, 10),
            # # Sergey
            # infantry=BaseStats(27.67, 27.67, 10, 10),
            # lancers=BaseStats(10, 10, 10, 10),
            # marksmen=BaseStats(10, 10, 10, 10),
            # # Sergey + Bahiti
            # infantry=BaseStats(27.67, 27.67, 10, 10),
            # lancers=BaseStats(10, 10, 10, 10),
            # marksmen=BaseStats(27.67, 27.67, 10, 10),
            # # Sergey + Lumak
            # infantry=BaseStats(27.67, 27.67, 10, 10),
            # lancers=BaseStats(27.67, 27.67, 10, 10),
            # marksmen=BaseStats(10, 10, 10, 10),
        ),
        heroes=(Patrick(), Lumak(), None),
        # heroes=(None, None, None),
    )

    pvp_fight(attacker, defender)


if __name__ == "__main__":
    main()
