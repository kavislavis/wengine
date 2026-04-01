from src.base import (
    Kinded,
    Army,
    BaseStats,
)
from src.fight import Fighter
from src.fights.bear import bear_fight
from src.heroes.gen1.seo import Seo
from src.troops import MarksmenT6


def main():
    def create_attacker() -> Fighter:
        return Fighter(
            army=Army(
                infantry={
                    # InfantryT1: 1,
                },
                lancers={
                    # LancersT1: 200,
                },
                marksmen={
                    MarksmenT6: 7000,
                },
            ),
            bonus_score=Kinded[BaseStats](
                infantry=BaseStats(63.3, 80.1, 18.3, 31.3),
                lancers=BaseStats(63.3, 63.3, 23.4, 18.3),
                marksmen=BaseStats(138.3, 121.1, 30.9, 25.1),
            ),
            heroes=(
                None,
                # Jessie(s1_lvl=3),
                Seo(s1_lvl=3),
                # Jasser(),
                None,
            ),
            # heroes=(None, None, None),
        )

    kills = bear_fight(create_attacker=create_attacker)
    print("total", kills)


if __name__ == "__main__":
    main()
