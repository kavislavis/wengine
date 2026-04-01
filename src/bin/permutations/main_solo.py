from typing import List

from src.base import (
    Kinded,
    BaseStats,
    Luck,
)
from src.bin.permutations.run_permutations import run_permutations, HeroEntry
from src.bin.permutations.utils import generate_troop_ratios
from src.hero import Hero
from src.heroes.gen2.alonso import Alonso
from src.heroes.gen2.flint import Flint
from src.heroes.gen3.mia import Mia
from src.heroes.gen4.reina import Reina
from src.troops import InfantryT10, LancersT10, MarksmenT10, Troop


def main():
    lead_infantry = [
        HeroEntry(Flint),
    ]

    lead_lancers = [
        HeroEntry(Mia),
        HeroEntry(Reina, stats=BaseStats(256.72, 256.72)),
    ]

    lead_marksmen = [
        HeroEntry(Alonso),
    ]

    ratios = generate_troop_ratios(step=1)

    base_stats = Kinded[BaseStats](
        infantry=BaseStats(
            attack_pct=584.7 - Flint.max_stats.attack_pct,
            defense_pct=652.9 - Flint.max_stats.defense_pct,
            lethality_pct=312.7,
            health_pct=500.5,
        ),
        lancers=BaseStats(
            attack_pct=662.8 - Mia.max_stats.attack_pct,
            defense_pct=625.0 - Mia.max_stats.defense_pct,
            lethality_pct=499.0,
            health_pct=294.1,
        ),
        marksmen=BaseStats(
            attack_pct=635.0 - Alonso.max_stats.attack_pct,
            defense_pct=583.7 - Alonso.max_stats.defense_pct,
            lethality_pct=514.5,
            health_pct=387.8,
        ),
    )

    opponent_stats = Kinded[BaseStats](
        infantry=BaseStats(700, 700, 700, 700),
        lancers=BaseStats(700, 700, 700, 700),
        marksmen=BaseStats(700, 700, 700, 700),
    )

    opponent_heroes = (
        None,
        None,
        None,
    )

    run_permutations(
        processes=4,
        fighter_mode="solo",
        luck_fighter=Luck.MEDIAN,
        luck_opponent=Luck.MEDIAN,
        capacity=144_810,
        troops=Kinded[Troop](
            infantry=InfantryT10,
            lancers=LancersT10,
            marksmen=MarksmenT10,
        ),
        leads=Kinded[List[type[Hero]]](
            infantry=lead_infantry,
            lancers=lead_lancers,
            marksmen=lead_marksmen,
        ),
        joiners=[None],
        ratios=ratios,
        base_stats=base_stats,
        opponent_stats=opponent_stats,
        opponent_heroes=opponent_heroes,
        opponent_joiners=(None, None, None, None),
        opponent_ratio=(100 / 3, 100 / 3, 100 /3),
        opponent_capacity=247_800,
        opponent_troops=Kinded[Troop](
            infantry=InfantryT10,
            lancers=LancersT10,
            marksmen=MarksmenT10,
        ),
    )


if __name__ == "__main__":
    main()
