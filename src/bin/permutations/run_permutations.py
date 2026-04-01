import math
from concurrent.futures import as_completed
from concurrent.futures.process import ProcessPoolExecutor
from dataclasses import dataclass
from itertools import product, combinations_with_replacement
from typing import Literal, List, Optional

from src.base import BaseStats, Kinded, FightMode, Luck
from src.bin.permutations.utils import generate_army
from src.fighter import Fighter
from src.fights.pvp import pvp_fight
from src.hero import Hero
from src.troops import Troop


@dataclass
class HeroEntry:
    hero: type[Hero]
    stats: Optional[BaseStats] = None
    s1_lvl: int = 5
    s2_lvl: int = 5
    s3_lvl: int = 5
    widget_lvl: int = 10


@dataclass
class _BestResult:
    balance: int
    done: int
    leads: Kinded[HeroEntry]
    joiners: tuple[type[Hero], type[Hero], type[Hero], type[Hero]]
    ratio: tuple[int, int, int]

    def str(self):
        result = (
            f"{'+' if self.balance > 0 else ''}{self.balance} "
            f"{self.leads.infantry.hero.name} "
            f"{self.leads.lancers.hero.name} "
            f"{self.leads.marksmen.hero.name} "
            f"{self.ratio[0]}/{self.ratio[1]}/{self.ratio[2]}"
        )

        if self.joiners[0]:
            result += (
                " "
                f"{self.joiners[0].name} {self.joiners[1].name} "
                f"{self.joiners[2].name} {self.joiners[3].name}"
            )

        return result


def _worker(
    fight_mode: FightMode,
    luck_fighter: Luck,
    luck_opponent: Luck,
    fighter_mode: Literal["solo", "rally", "garrison"],
    capacity: int,
    troops: Kinded[Troop],
    leads: Kinded[HeroEntry],
    joiner_combos: List[tuple[type[Hero], type[Hero], type[Hero], type[Hero]]],
    ratios: List[tuple[int, int, int]],
    base_stats: Kinded[BaseStats],
    opponent_stats: Kinded[BaseStats],
    opponent_heroes: tuple[type[Hero]],
    opponent_joiners: tuple[type[Hero]],
    opponent_ratio: tuple[int, int, int],
    opponent_capacity: Optional[int] = None,
    opponent_troops: Optional[Kinded[Troop]] = None,
):
    if not opponent_capacity:
        opponent_capacity = capacity

    if not opponent_troops:
        opponent_troops = troops

    done = 0
    best_balance = -(10**18)

    best_leads: Optional[tuple] = None
    best_joiners: Optional[tuple] = None
    best_ratio: Optional[tuple] = None

    for joiner_tuple in joiner_combos:
        for ratio in ratios:
            done += 1
            fighter = Fighter.create_from(
                mode=fighter_mode,
                army=generate_army(capacity=capacity, ratio=ratio, troops=troops),
                base_stats=base_stats,
                heroes=(
                    leads.infantry.hero(
                        stats=leads.infantry.stats or leads.infantry.hero.max_stats,
                        s1_lvl=leads.infantry.s1_lvl,
                        s2_lvl=leads.infantry.s2_lvl,
                        s3_lvl=leads.infantry.s3_lvl,
                        widget_lvl=leads.infantry.widget_lvl,
                    ),
                    leads.lancers.hero(
                        stats=leads.lancers.stats or leads.lancers.hero.max_stats,
                        s1_lvl=leads.lancers.s1_lvl,
                        s2_lvl=leads.lancers.s2_lvl,
                        s3_lvl=leads.lancers.s3_lvl,
                        widget_lvl=leads.lancers.widget_lvl,
                    ),
                    leads.marksmen.hero(
                        stats=leads.marksmen.stats or leads.marksmen.hero.max_stats,
                        s1_lvl=leads.marksmen.s1_lvl,
                        s2_lvl=leads.marksmen.s2_lvl,
                        s3_lvl=leads.marksmen.s3_lvl,
                        widget_lvl=leads.marksmen.widget_lvl,
                    ),
                ),
                joiners=(
                    joiner_tuple[0](s1_lvl=5) if joiner_tuple[0] else None,
                    joiner_tuple[1](s1_lvl=5) if joiner_tuple[1] else None,
                    joiner_tuple[2](s1_lvl=5) if joiner_tuple[2] else None,
                    joiner_tuple[3](s1_lvl=5) if joiner_tuple[3] else None,
                ),
            )

            opponent = Fighter(
                army=generate_army(
                    capacity=opponent_capacity,
                    ratio=opponent_ratio,
                    troops=opponent_troops,
                ),
                bonus_score=opponent_stats,
                heroes=(
                    (
                        opponent_heroes[0](s1_lvl=5, s2_lvl=5, s3_lvl=5)
                        if opponent_heroes[0]
                        else None
                    ),
                    (
                        opponent_heroes[1](s1_lvl=5, s2_lvl=5, s3_lvl=5)
                        if opponent_heroes[1]
                        else None
                    ),
                    (
                        opponent_heroes[2](s1_lvl=5, s2_lvl=5, s3_lvl=5)
                        if opponent_heroes[2]
                        else None
                    ),
                ),
                joiners=(
                    opponent_joiners[0](s1_lvl=5) if opponent_joiners[0] else None,
                    opponent_joiners[1](s1_lvl=5) if opponent_joiners[1] else None,
                    opponent_joiners[2](s1_lvl=5) if opponent_joiners[2] else None,
                    opponent_joiners[3](s1_lvl=5) if opponent_joiners[3] else None,
                ),
            )

            report = pvp_fight(
                attacker=fighter,
                defender=opponent,
                mode=fight_mode,
                luck_attacker=luck_fighter,
                luck_defender=luck_opponent,
            )

            balance = math.ceil(fighter.total_left() - opponent.total_left())
            if balance >= best_balance:
                best_balance = balance
                best_leads = leads
                best_joiners = joiner_tuple
                best_ratio = ratio

    return _BestResult(
        balance=best_balance,
        done=done,
        leads=best_leads,
        joiners=best_joiners,
        ratio=best_ratio,
    )


def run_permutations(
    processes: int,
    fighter_mode: Literal["solo", "rally", "garrison"],
    luck_fighter: Luck,
    luck_opponent: Luck,
    capacity: int,
    troops: Kinded[Troop],
    leads: Kinded[List[type[Hero]]],
    joiners: List[type[Hero]],
    ratios: List[tuple[int, int, int]],
    base_stats: Kinded[BaseStats],
    opponent_stats: Kinded[BaseStats],
    opponent_heroes: tuple[type[Hero]],
    opponent_joiners: tuple[type[Hero]],
    opponent_ratio: tuple[int, int, int],
    opponent_capacity: Optional[int] = None,
    opponent_troops: Optional[Kinded[Troop]] = None,
):
    lead_combos = list(product(leads.infantry, leads.lancers, leads.marksmen))
    joiner_combos = list(combinations_with_replacement(joiners, 4))

    total = len(lead_combos) * len(joiner_combos) * len(ratios)
    print("Total combinations:", total)
    print(
        f"Leads: {len(lead_combos)} | Joiners: {len(joiner_combos)} | Ratios: {len(ratios)}"
    )

    chunks_per_lead = max(1, processes * 8)
    chunk_size = math.ceil(len(joiner_combos) / chunks_per_lead)

    done = 0
    best_balance = -(10**18)
    best_result: Optional[_BestResult] = None

    futures = []

    executor = ProcessPoolExecutor(max_workers=processes)
    for leads in lead_combos:
        for start in range(0, len(joiner_combos), chunk_size):
            end = min(len(joiner_combos), start + chunk_size)

            future = executor.submit(
                _worker,
                FightMode.CONVERGE,
                luck_fighter,
                luck_opponent,
                fighter_mode,
                capacity,
                troops,
                Kinded[Hero](
                    infantry=leads[0],
                    lancers=leads[1],
                    marksmen=leads[2],
                ),
                joiner_combos[start:end],
                ratios,
                base_stats,
                opponent_stats,
                opponent_heroes,
                opponent_joiners,
                opponent_ratio,
                opponent_capacity,
                opponent_troops,
            )

            futures.append(future)

    for fut in as_completed(futures):
        result: _BestResult = fut.result()
        done += result.done

        if result.balance > best_balance * 0.99:
            print(f"{result.str()} | progress {done}/{total}")

            if result.balance >= best_balance:
                best_balance = result.balance
                best_result = result

    print("Final best:")
    print(best_result.str())
