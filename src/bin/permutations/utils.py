import math
from typing import List

from src.base import (
    Kinded,
)
from src.fighter import Army
from src.troops import (
    Troop,
)


def generate_troop_ratios(
    step: int = 1,
    total: int = 100,
    min_infantry: int = 40,
    max_infantry: int = 70,
    min_lancers: int = 0,
    max_lancers: int = 60,
    min_marksmen: int = 0,
    max_marksmen: int = 60,
) -> List[tuple[int, int, int]]:
    if step <= 0:
        raise ValueError("step must be > 0")
    if total < 0:
        raise ValueError("total must be >= 0")

    ratios: List[tuple[int, int, int]] = []
    for a in range(min_infantry, min(total, max_infantry) + 1, step):
        for b in range(min_lancers, min(total - a, max_lancers) + 1, step):
            c = total - a - b
            if c < min_marksmen or c > max_marksmen:
                continue

            ratios.append((a, b, c))

    return ratios


def generate_army(
    capacity: int,
    ratio: tuple[int, int, int],
    troops: Kinded[type[Troop]],
):
    inf_count = math.ceil(capacity * ratio[0] / 100)
    lnc_count = math.ceil(capacity * ratio[1] / 100)
    mm_count = capacity - inf_count - lnc_count

    return Army(
        infantry={
            troops.infantry: inf_count,
        },
        lancers={
            troops.lancers: lnc_count,
        },
        marksmen={
            troops.marksmen: mm_count,
        },
    )
