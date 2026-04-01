import sys

from rich.console import Console
from rich.text import Text

from src.base import TroopKind
from src.fighter import Fighter

console = Console(
    force_terminal=True,
    color_system="truecolor",
    file=sys.stdout,
)


def _fmt_pct(a: float, b: float, *, tol: float = 50) -> Text:
    # a, b are already in percent units (e.g. 12.3 means 12.3%)
    diff = a - b
    if abs(diff) <= tol:
        style = "grey70"
    elif diff > 0:
        style = "green"
    else:
        style = "red"

    return Text(f"{a:.0f}%".center(6), style=style)


def _fmt_pwr(a: float, b: float, *, tol: float = 200) -> Text:
    # a, b are already in percent units (e.g. 12.3 means 12.3%)
    diff = a - b
    if abs(diff) <= tol:
        style = "grey70"
    elif diff > 0:
        style = "green"
    else:
        style = "red"

    return Text(f"{a:.0f}".center(6), style=style)


def _fmt_coef(a: float, b: float, *, tol: float = 0.05) -> Text:
    # a, b are already in percent units (e.g. 12.3 means 12.3%)
    diff = a - b
    if abs(diff) <= tol:
        style = "grey70"
    elif diff > 0:
        style = "green"
    else:
        style = "red"

    return Text(f"{a:.2f}".center(6), style=style)


def print_stats(attacker: Fighter, defender: Fighter):
    for kind in TroopKind:
        console.print(f"{kind.name:^24}")

        def line(label: str, get):
            a = get(attacker.bonus_score[kind])
            d = get(defender.bonus_score[kind])

            console.print(
                _fmt_pct(a, d),
                f"{label:^11}",
                _fmt_pct(d, a),
                sep=" ",
            )

        line("attack", lambda s: s.attack_pct)
        line("defense", lambda s: s.defense_pct)
        line("lethality", lambda s: s.lethality_pct)
        line("health", lambda s: s.health_pct)


def print_power(attacker: Fighter, defender: Fighter):
    for kind in TroopKind:
        console.print(f"{kind.name:^24}")

        def line(label: str, get):
            a = get(attacker.power[kind])
            d = get(defender.power[kind])

            console.print(
                _fmt_pwr(a, d),
                f"{label:^11}",
                _fmt_pwr(d, a),
                sep=" ",
            )

        line("attack", lambda s: s.damage)
        line("defense", lambda s: s.absorption)


def print_dmg_coefs(attacker: Fighter, defender: Fighter):
    coefs = (
        ("mm -> inf", TroopKind.MARKSMEN, TroopKind.INFANTRY),
        ("lnc -> inf", TroopKind.LANCERS, TroopKind.INFANTRY),
        ("lnc -> mm", TroopKind.LANCERS, TroopKind.MARKSMEN),
        ("inf -> inf", TroopKind.INFANTRY, TroopKind.INFANTRY),
    )

    for label, kind, target in coefs:

        a = attacker.power[kind].damage / defender.power[target].absorption
        d = defender.power[kind].damage / attacker.power[target].absorption
        console.print(
            _fmt_coef(a, d),
            label.center(11),
            _fmt_coef(d, a),
            sep=" ",
        )


def print_skill_activations(fighter: Fighter):
    for hero in fighter.heroes:
        print(hero.name)
        for skill in hero.skills:
            print("\t", type(skill).__name__, skill.activations())
