from collections import defaultdict
from typing import Callable, List

from src.base import TroopKind, Kinded, BaseStats, Luck, AttackNums
from src.fight import calculate_attack_kills, FightMode
from src.fighter import Army, Fighter
from src.skills import OnNewRoundData, OnFightData, Curse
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
    mode: FightMode = FightMode.NORMAL,
    luck: Luck = Luck.MEDIAN,
):
    curses_on_attacker: defaultdict[int, List[Curse]] = defaultdict(list)
    curses_on_defender: defaultdict[int, List[Curse]] = defaultdict(list)

    luck_attacker = luck
    luck_defender = Luck.MEDIAN

    attack_nums_attacker = AttackNums()
    attack_nums_defender = AttackNums()

    total_kills = 0
    for round_index in range(rounds):
        attacker = create_attacker()
        defender = _create_bear()

        min_army_troops = min(attacker.army.troop_count(), defender.army.troop_count())

        attacker.skills.on_fight(
            OnFightData(
                mode=mode,
                troop_count=attacker.kinded_left(),
            )
        )
        defender.skills.on_fight(
            OnFightData(
                mode=mode,
                troop_count=defender.kinded_left(),
            )
        )

        print(
            f"round {round_index} |", attacker.troops_str(), "vs", defender.troops_str()
        )

        attacker.skills.on_new_round(
            OnNewRoundData(
                mode=mode,
                luck=luck_attacker,
                round_index=round_index,
                troop_count=attacker.kinded_left(),
                curses=curses_on_defender,
            )
        )
        defender.skills.on_new_round(
            OnNewRoundData(
                mode=mode,
                luck=luck_defender,
                round_index=round_index,
                troop_count=defender.kinded_left(),
                curses=curses_on_attacker,
            )
        )

        # fatigue_mul = 1 - round_index / 10000
        fatigue_mul = 1

        # attacker -> defender
        round_kills = 0
        for kind in TroopKind:
            kills = calculate_attack_kills(
                mode=mode,
                round_index=round_index,
                kind=kind,
                attack_nums_attacker=attack_nums_attacker,
                attack_nums_defender=attack_nums_defender,
                attacker=attacker,
                defender=defender,
                min_army_troops=min_army_troops,
                curses_on_attacker=curses_on_attacker,
                curses_on_defender=curses_on_defender,
                luck_attacker=luck_attacker,
                luck_defender=luck_defender,
            )

            round_kills += kills.infantry * fatigue_mul
            round_kills += kills.lancers * fatigue_mul
            round_kills += kills.marksmen * fatigue_mul

        print(f"dead round {round_index}", round_kills)
        total_kills += round_kills

    return total_kills
