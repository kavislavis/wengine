from typing import List

from src.base import (
    Kinded,
    BaseStats,
    Luck,
)
from src.bin.permutations.run_permutations import run_permutations, HeroEntry
from src.bin.permutations.utils import generate_troop_ratios
from src.hero import Hero
from src.heroes.gen1.jero import Jero
from src.heroes.gen1.jessie import Jessie
from src.heroes.gen1.ling import Ling
from src.heroes.gen1.lumak import Lumak
from src.heroes.gen1.patrick import Patrick
from src.heroes.gen1.seo import Seo
from src.heroes.gen1.sergey import Sergey
from src.heroes.gen2.alonso import Alonso
from src.heroes.gen2.flint import Flint
from src.heroes.gen2.philly import Philly
from src.heroes.gen3.greg import Greg
from src.heroes.gen3.mia import Mia
from src.heroes.gen4.ahmose import Ahmose
from src.heroes.gen4.lynn import Lynn
from src.heroes.gen4.reina import Reina
from src.troops import InfantryT10, LancersT10, MarksmenT10, Troop


def main():
    lead_infantry = [
        HeroEntry(Jero),  # Gen 1
        # HeroEntry(Natalia),  # Gen 1
        # HeroEntry(Flint),  # Gen 2
        # HeroEntry(Logan),  # Gen 3
        # HeroEntry(Ahmose),  # Gen 4
    ]

    lead_lancers = [
        # HeroEntry(Molly),  # Gen 1
        # HeroEntry(Philly),  # Gen 2
        HeroEntry(Mia),  # Gen 3
        HeroEntry(Reina),  # Gen 4
    ]

    lead_marksmen = [
        # HeroEntry(Bahiti),  # Gen 1
        # HeroEntry(Zinman),  # Gen 1
        HeroEntry(Alonso),  # Gen 2
        HeroEntry(Greg),  # Gen 3
        # HeroEntry(Lynn),  # Gen 4
    ]

    joiners = [
        ### Gen 1
        Sergey,
        # Molly,  # Just Sergey with RNG
        Jessie,
        Ling,
        Lumak,
        Patrick,
        Seo,
        # Zinman,
        ### Gen 2
        # Philly,
        # Alonso,  # Just Jessie with RNG
        ### Gen 3
        Mia,
        Greg,
        ### Gen 4
        # Reina,
        # Lynn,  # Just Jessie with RNG
        Flint,
    ]

    ratios = [
        (50, 20, 30),
        # (60, 20, 20),
        # (60, 15, 25),
        # (60, 10, 30),
        # (55, 15, 30),
        # (50, 15, 35),
    ]

    # Generating ratios is cool but slow
    # ratios = generate_troop_ratios(step=5)

    # Without widget, city & hero stats, but with hero gear leth & hp, as the
    # stats from widget and hero will be applied during permutations, but city
    # buffs will be cancelled by the opponent's city debuffs so they are noise
    base_stats = Kinded[BaseStats](
        infantry=BaseStats(
            attack_pct=940,
            defense_pct=835,
            lethality_pct=1230,
            health_pct=1167,
        ),
        lancers=BaseStats(
            attack_pct=950,
            defense_pct=890,
            lethality_pct=1050,
            health_pct=1006,
        ),
        marksmen=BaseStats(
            attack_pct=824,
            defense_pct=780,
            lethality_pct=1092,
            health_pct=1000,
        ),
    )

    # With widget & hero stats but without city buffs
    # (needs to be divided by 1.2 manually from what's on the report)
    # opponent_stats = Kinded[BaseStats](
    #     infantry=BaseStats(1400, 1333, 1536, 1756),
    #     lancers=BaseStats(1175, 1070, 1260, 1340),
    #     marksmen=BaseStats(1350, 1200, 1366, 1350),
    # )

    # Or just straight from the scout report but with the div_by helper
    opponent_stats = Kinded[BaseStats](
        infantry=BaseStats(1677, 1500, 1644, 1908).div_by(1.2),
        lancers=BaseStats(1411, 1283, 1512, 1609).div_by(1.2),
        marksmen=BaseStats(1621, 1440, 1640, 1618).div_by(1.2),
    )

    opponent_heroes = (
        Ahmose,
        Philly,
        Lynn,
    )

    opponent_joiners = (
        Patrick,
        Patrick,
        Patrick,
        Patrick,
    )

    run_permutations(
        processes=20,
        fighter_mode="rally",  # "garrison" if simulating defense rally
        luck_fighter=Luck.SLIGHT_BAD_LUCK,
        luck_opponent=Luck.MEDIAN,
        capacity=1_200_000,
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
        joiners=joiners,
        ratios=ratios,
        base_stats=base_stats,
        opponent_stats=opponent_stats,
        opponent_heroes=opponent_heroes,
        opponent_joiners=opponent_joiners,
        opponent_ratio=(50, 20, 30),
    )


if __name__ == "__main__":
    main()
