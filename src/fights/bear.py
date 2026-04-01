from typing import Callable

from src.base import TroopKind, Army, Kinded, BaseStats
from src.fight import Fighter, calculate_attack_kills
from src.troops import InfantryBear


def _create_bear():
    return Fighter(
        army=Army(
            infantry={
                InfantryBear: 5000,
            },
            lancers={},
            marksmen={},
        ),
        bonus_score=Kinded[BaseStats](
            infantry=BaseStats(),
            lancers=BaseStats(),
            marksmen=BaseStats(),
        ),
        heroes=(None, None, None),
    )

def bear_fight(
    create_attacker: Callable[[], Fighter],
    rounds: int = 10,
):
    total_kills = 0
    for round_index in range(rounds):
        attacker = create_attacker()
        defender = _create_bear()

        min_army_troops = min(attacker.army.troop_count(), defender.army.troop_count())

        attacker.skills.on_fight(attacker.kinded_left())
        defender.skills.on_fight(defender.kinded_left())

        print(
            f"round {round_index} |", attacker.troops_str(), "vs", defender.troops_str()
        )

        attacker.skills.on_new_round(round_index, attacker.kinded_left())
        defender.skills.on_new_round(round_index, defender.kinded_left())

        # fatigue_mul = 1 - round_index / 10000
        fatigue_mul = 1

        # attacker -> defender
        round_kills = 0
        for kind in TroopKind:
            kills = calculate_attack_kills(
                round_index=round_index,
                kind=kind,
                attacker=attacker,
                defender=defender,
                min_army_troops=min_army_troops,
            )

            round_kills += kills.infantry * fatigue_mul
            round_kills += kills.lancers * fatigue_mul
            round_kills += kills.marksmen * fatigue_mul

        print(f"dead round {round_index}", round_kills)
        total_kills += round_kills

    return total_kills
