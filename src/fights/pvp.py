from collections import defaultdict
from typing import List

from src.base import (
    Kinded,
    TroopKind,
    BattleReport,
    FightMode,
    Luck,
    AttackNums,
)
from src.fight import Fighter, calculate_attack_kills
from src.skills import OnNewRoundData, Curse

_dog_enabled = False
# _dog_enabled = True


def dog(*data):
    if _dog_enabled:
        print(*data)


def pvp_fight(
    attacker: Fighter,
    defender: Fighter,
    mode: FightMode = FightMode.NORMAL,
    luck_attacker: Luck = Luck.MEDIAN,
    luck_defender: Luck = Luck.MEDIAN,
):
    min_army_troops = min(attacker.army.troop_count(), defender.army.troop_count())

    attacker.skills.on_fight(attacker.kinded_left())
    defender.skills.on_fight(defender.kinded_left())

    curses_on_attacker: defaultdict[int, List[Curse]] = defaultdict(list)
    curses_on_defender: defaultdict[int, List[Curse]] = defaultdict(list)

    attack_nums_attacker = AttackNums()
    attack_nums_defender = AttackNums()

    round_index = 0
    while attacker.total_left() > 0 and defender.total_left() > 0:
        dog(
            f"round {round_index:<3} |", attacker.troops_str(), "vs", defender.troops_str()
        )

        attacker.skills.on_new_round(
            OnNewRoundData(
                mode=mode,
                round_index=round_index,
                luck=luck_attacker,
                troop_count=attacker.kinded_left(),
                curses=curses_on_defender,
            )
        )
        defender.skills.on_new_round(
            OnNewRoundData(
                mode=mode,
                round_index=round_index,
                luck=luck_defender,
                troop_count=defender.kinded_left(),
                curses=curses_on_attacker,
            )
        )

        # fatigue_mul = 1 - round_index / 10000
        fatigue_mul = 1

        # print("")
        # print("ATTACKER ATTACK")

        # attacker -> defender
        attacker_kills: List[Kinded[int]] = []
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

            attacker_kills.append(kills)

        # print("")
        # print("DEFENDER ATTACK")

        # defender -> attacker
        defender_kills: List[Kinded[int]] = []
        for kind in TroopKind:
            kills = calculate_attack_kills(
                mode=mode,
                round_index=round_index,
                kind=kind,
                attack_nums_attacker=attack_nums_defender,
                attack_nums_defender=attack_nums_attacker,
                attacker=defender,
                defender=attacker,
                min_army_troops=min_army_troops,
                curses_on_attacker=curses_on_defender,
                curses_on_defender=curses_on_attacker,
                luck_attacker=luck_defender,
                luck_defender=luck_attacker,
            )

            defender_kills.append(kills)

        for kills in attacker_kills:
            defender.dead.infantry += kills.infantry * fatigue_mul
            defender.dead.lancers += kills.lancers * fatigue_mul
            defender.dead.marksmen += kills.marksmen * fatigue_mul

        for kills in defender_kills:
            attacker.dead.infantry += kills.infantry * fatigue_mul
            attacker.dead.lancers += kills.lancers * fatigue_mul
            attacker.dead.marksmen += kills.marksmen * fatigue_mul

        # dog(f"dead round {round_index}", defender.dead)
        # dog(f"dead round {round_index}", attacker.dead)
        # dog("")

        round_index += 1

    dog("Attacker left", attacker.troops_str(), "total", attacker.total_left())
    dog("Defender left", defender.troops_str(), "total", defender.total_left())

    return BattleReport(
        total_rounds=round_index,
        left_attacker=attacker.kinded_left(),
        left_defender=defender.kinded_left(),
    )
