from src.base import (
    Kinded,
    BaseStats,
)
from src.fighter import Fighter, Army
from src.fights.pvp import pvp_fight
from src.heroes.gen1.jessie import JessieS1
from src.heroes.gen2.alonso import AlonsoS1
from src.troops import (
    LancersT6,
    InfantryT6,
    MarksmenT6,
)


def main():
    attacker = Fighter(
        army=Army(
            infantry={InfantryT6: 500},
            lancers={LancersT6: 200},
            marksmen={MarksmenT6: 300},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(400, 400, 400, 400),
            lancers=BaseStats(400, 400, 400, 400),
            marksmen=BaseStats(400, 400, 400, 400),
        ),
        heroes=(None, None, None),
    )

    attacker.skills.skills.append(JessieS1(level=4))

    defender = Fighter(
        army=Army(
            infantry={InfantryT6: 500},
            lancers={LancersT6: 200},
            marksmen={MarksmenT6: 300},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(400, 400, 400, 400),
            lancers=BaseStats(400, 400, 400, 400),
            marksmen=BaseStats(400, 400, 400, 400),
        ),
        heroes=(None, None, None),
    )

    defender.skills.skills.append(AlonsoS1(level=5))

    report = pvp_fight(
        attacker=attacker,
        defender=defender,
        # mode=FightMode.CONVERGE,
        # luck_attacker=Luck.SLIGHT_BAD_LUCK,
    )

    print(attacker.total_left(), defender.total_left())


if __name__ == "__main__":
    main()
