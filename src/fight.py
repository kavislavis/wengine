import math
from collections import defaultdict
from typing import List

from src.base import Kinded, TroopKind, FightMode, Luck, AttackNums
from src.fighter import Fighter
from src.skills import (
    DamageStage,
    GetMulData,
    GetSkillKillsData,
    OnAttackData,
    Curse,
    GetPreferredTargetData,
)

_dog_enabled = False
# _dog_enabled = True


def dog(*data):
    if _dog_enabled:
        print(*data)


def calculate_skill_kills(
    mode: FightMode,
    attack_chance: float,
    luck_attacker: Luck,
    luck_defender: Luck,
    round_index: int,
    attack_nums_attacker: AttackNums,
    attack_nums_defender: AttackNums,
    kind: TroopKind,
    target: TroopKind,
    attacker: Fighter,
    defender: Fighter,
    base_kills: float,
    curses_on_attacker: defaultdict[int, List[Curse]],
    curses_on_defender: defaultdict[int, List[Curse]],
) -> float:
    def get_dmg_mul(stage: DamageStage) -> float:
        return attacker.skills.get_mul(
            GetMulData(
                mode=mode,
                luck=luck_attacker,
                chance=attack_chance,
                round_index=round_index,
                attack_num=attack_nums_attacker.total,
                attacks_by_kind=attack_nums_attacker.by[kind],
                attacks_on_kind=attack_nums_defender.on[kind],
                attacks_on_target=attack_nums_attacker.on[target],
                stage=stage,
                attacker=kind,
                defender=target,
                curses=curses_on_defender,
            )
        )

    def get_def_mul(stage: DamageStage) -> float:
        return defender.skills.get_mul(
            GetMulData(
                mode=mode,
                luck=luck_defender,
                chance=attack_chance,
                round_index=round_index,
                attack_num=attack_nums_attacker.total,
                attacks_by_kind=attack_nums_attacker.by[kind],
                attacks_on_kind=attack_nums_defender.on[kind],
                attacks_on_target=attack_nums_attacker.on[target],
                stage=stage,
                attacker=kind,
                defender=target,
                curses=curses_on_attacker,
            )
        )

    def get_dodge_mul(stage: DamageStage) -> float:
        return defender.skills.get_dodge_mul(
            GetMulData(
                mode=mode,
                luck=luck_defender,
                chance=attack_chance,
                round_index=round_index,
                attack_num=attack_nums_attacker.total,
                attacks_by_kind=attack_nums_attacker.by[kind],
                attacks_on_kind=attack_nums_defender.on[kind],
                attacks_on_target=attack_nums_attacker.on[target],
                stage=stage,
                attacker=kind,
                defender=target,
                curses=curses_on_attacker,
            )
        )

    # Troops skills e.g. mm increased damage to inf
    troop_dmg_mul = get_dmg_mul(DamageStage.TROOP_DAMAGE)
    troop_def_mul = get_def_mul(DamageStage.TROOP_DEFENSE)
    troop_kills = base_kills * troop_dmg_mul / troop_def_mul
    dog(
        "troop kills",
        troop_kills,
        "dmg",
        troop_dmg_mul,
        "def",
        troop_def_mul,
    )

    attack_up_mul = get_dmg_mul(DamageStage.ATTACK_UP)
    attack_down_mul = get_def_mul(DamageStage.ATTACK_DOWN)
    defense_mul = get_def_mul(DamageStage.DEFENSE)
    attack_kills = troop_kills * attack_up_mul / attack_down_mul / defense_mul
    dog(
        "atk kills",
        attack_kills,
        "atk up",
        attack_up_mul,
        "atk down",
        attack_down_mul,
        "def",
        defense_mul,
    )

    leth_mul = get_dmg_mul(DamageStage.LETHALITY)
    health_mul = get_def_mul(DamageStage.HEALTH)
    base_leth_kills = attack_kills * leth_mul / health_mul
    dog(
        "leth kills",
        base_leth_kills,
        "dmg",
        leth_mul,
        "def",
        health_mul,
    )

    dmg_dealt_up_mul = get_dmg_mul(DamageStage.DAMAGE_DEALT_UP)
    dmg_dealt_down_mul = get_def_mul(DamageStage.DAMAGE_DEALT_DOWN)
    dmg_dealt_kills = base_leth_kills * dmg_dealt_up_mul / dmg_dealt_down_mul
    dog(
        "dmg dealt kills",
        dmg_dealt_kills,
        "dmg",
        dmg_dealt_up_mul,
        "def",
        dmg_dealt_down_mul,
    )

    dmg_taken_up_mul = get_dmg_mul(DamageStage.DAMAGE_TAKEN_UP)
    dmg_taken_down_mul = get_def_mul(DamageStage.DAMAGE_TAKEN_DOWN)
    dmg_taken_kills = dmg_dealt_kills * dmg_taken_up_mul / dmg_taken_down_mul
    dog(
        "dmg taken kills",
        dmg_taken_kills,
        "dmg",
        dmg_taken_up_mul,
        "def",
        dmg_taken_down_mul,
    )

    # Now we separate into two branches: normal damage and skill damage.
    # Skill damage goes first according to how Gwen S1 works

    def get_skill_kills(stage: DamageStage, coef: float) -> float:
        return attacker.skills.get_skill_kills(
            GetSkillKillsData(
                mode=mode,
                luck=luck_attacker,
                round_index=round_index,
                attack_num=attack_nums_attacker.total,
                attacks_by_kind=attack_nums_attacker.by[kind],
                attacks_on_kind=attack_nums_defender.on[kind],
                attacks_on_target=attack_nums_attacker.on[target],
                stage=stage,
                attacker=kind,
                defender=target,
                base_kills=dmg_taken_kills,
                coef=coef,
                curses=curses_on_defender,
            )
        )

    # Compute skill damage multipliers
    skill_dmg_mul = get_dmg_mul(DamageStage.SKILL_DAMAGE_UP)
    skill_def_mul = get_def_mul(DamageStage.SKILL_DAMAGE_DOWN)
    skill_dmg_coef = skill_dmg_mul / skill_def_mul

    skill_kills = get_skill_kills(
        stage=DamageStage.SKILL_DAMAGE,
        coef=skill_dmg_coef,
    )

    # Normal damage multipliers
    normal_dmg_mul = get_dmg_mul(DamageStage.NORMAL_DAMAGE_UP)
    normal_def_mul = get_def_mul(DamageStage.NORMAL_DAMAGE_DOWN)
    normal_dmg_kills = dmg_taken_kills * normal_dmg_mul / normal_def_mul
    dog(
        "normal dmg kills",
        normal_dmg_kills,
        "dmg",
        normal_dmg_mul,
        "def",
        normal_def_mul,
    )

    # A workaround for Volley until we find something better. My tests show:
    # 1. Volley doesn't increase skill damage, so it must be happening in the
    # normal damage stage
    # 2. Volley multiplies with Reina, so the only way for this to happen is if
    # there is another NORMAL_DAMAGE_UP stage
    normal_dmg_mul_2 = get_dmg_mul(DamageStage.NORMAL_DAMAGE_UP_2)
    normal_dmg_kills *= normal_dmg_mul_2
    dog(
        "normal dmg kills 2",
        normal_dmg_kills,
        "dmg",
        normal_dmg_mul_2,
    )

    dodge_mul = get_dodge_mul(DamageStage.DODGE_NORMAL_DAMAGE)
    dodge_dmg = normal_dmg_kills * dodge_mul
    dodged_kills = max(0, normal_dmg_kills - dodge_dmg)

    total_damage_kills = dodged_kills + skill_kills

    extra_dmg_mul = get_dmg_mul(DamageStage.EXTRA_DAMAGE_UP)
    extra_def_mul = get_def_mul(DamageStage.EXTRA_DAMAGE_DOWN)
    extra_dmg_coef = extra_dmg_mul / extra_def_mul

    extra_kills = get_skill_kills(
        stage=DamageStage.EXTRA_DAMAGE,
        coef=extra_dmg_coef,
    )

    final_kills = total_damage_kills + extra_kills
    return final_kills


def calculate_chanced_attack_kills(
    mode: FightMode,
    luck_attacker: Luck,
    luck_defender: Luck,
    attack_chance: float,
    round_index: int,
    attack_nums_attacker: AttackNums,
    attack_nums_defender: AttackNums,
    effective_count: TroopKind,
    kind: TroopKind,
    target: TroopKind,
    attacker: Fighter,
    defender: Fighter,
    curses_on_attacker: defaultdict[int, List[Curse]],
    curses_on_defender: defaultdict[int, List[Curse]],
) -> float:
    result = 0

    # print(kind, "->", target, f"{attack_chance * 100:.2f}%")
    dog(kind, "->", target, f"{attack_chance * 100:.2f}%")
    skip_attack = attacker.skills.on_attack(
        OnAttackData(
            mode=mode,
            luck=luck_attacker,
            chance=attack_chance,
            round_index=round_index,
            attack_num=attack_nums_attacker.total,
            attacks_by_kind=attack_nums_attacker.by[kind],
            attacks_on_kind=attack_nums_defender.on[kind],
            attacks_on_target=attack_nums_attacker.on[target],
            kind=kind,
            target=target,
            curses=curses_on_defender,
        )
    )

    if skip_attack:
        return result

    damage = attacker.power[kind].damage
    absorb = defender.power[target].absorption
    base_kills = effective_count * damage / absorb / 100
    chanced_kills = base_kills * attack_chance

    dog(
        "\teffective count",
        effective_count,
        "dmg",
        damage,
        "absorb",
        absorb,
        "kills",
        base_kills,
        "chanced",
        chanced_kills,
    )

    skill_kills = calculate_skill_kills(
        mode=mode,
        attack_chance=attack_chance,
        luck_attacker=luck_attacker,
        luck_defender=luck_defender,
        round_index=round_index,
        attack_nums_attacker=attack_nums_attacker,
        attack_nums_defender=attack_nums_defender,
        kind=kind,
        target=target,
        attacker=attacker,
        defender=defender,
        base_kills=chanced_kills,
        curses_on_attacker=curses_on_attacker,
        curses_on_defender=curses_on_defender,
    )

    return skill_kills


def calculate_attack_kills(
    mode: FightMode,
    round_index: int,
    kind: TroopKind,
    attack_nums_attacker: AttackNums,
    attack_nums_defender: AttackNums,
    attacker: Fighter,
    defender: Fighter,
    min_army_troops: int,
    curses_on_attacker: defaultdict[int, List[Curse]],
    curses_on_defender: defaultdict[int, List[Curse]],
    luck_attacker: Luck = Luck.MEDIAN,
    luck_defender: Luck = Luck.MEDIAN,
) -> Kinded[int]:
    result = Kinded[int](infantry=0, lancers=0, marksmen=0)
    attacking_troops = attacker.kind_left(kind)
    if attacking_troops <= 0:
        return result

    effective_count = math.ceil((attacking_troops**0.5) * (min_army_troops**0.5))

    target_chances: Kinded[int] = attacker.skills.get_preferred_target(
        GetPreferredTargetData(
            mode=mode,
            luck=luck_attacker,
            round_index=round_index,
            attacker=kind,
        )
    )

    chance_to_frontline = 100
    chances: Kinded[int] = Kinded[int](infantry=0, lancers=0, marksmen=0)

    for tk in TroopKind:
        chance = target_chances[tk]
        if chance > 0 and defender.army.kind_count(tk) > 0:
            chance_to_frontline -= chance
            chances[tk] = chance

    attacks = [
        (defender.frontline(), chance_to_frontline),
        (TroopKind.INFANTRY, chances.infantry),
        (TroopKind.LANCERS, chances.lancers),
        (TroopKind.MARKSMEN, chances.marksmen),
    ]

    for target, chance in attacks:
        if chance == 0:
            continue

        attack_nums_attacker.total += chance / 100
        attack_nums_attacker.by[kind] += chance / 100
        attack_nums_attacker.on[target] += chance / 100

        kills = calculate_chanced_attack_kills(
            mode=mode,
            luck_attacker=luck_attacker,
            luck_defender=luck_defender,
            attack_chance=chance / 100,
            round_index=round_index,
            attack_nums_attacker=attack_nums_attacker,
            attack_nums_defender=attack_nums_defender,
            effective_count=effective_count,
            kind=kind,
            target=target,
            attacker=attacker,
            defender=defender,
            curses_on_attacker=curses_on_attacker,
            curses_on_defender=curses_on_defender,
        )

        result[target] += kills

    return result
