from __future__ import annotations

import random
from collections import defaultdict
from dataclasses import dataclass
from enum import StrEnum
from typing import Protocol, List, Optional

from src.base import Kinded, TroopKind, FightMode, Luck


class DamageStage(StrEnum):
    # Troops skills
    TROOP_DAMAGE = "troop_damage"
    TROOP_DEFENSE = "troop_defense"

    ATTACK_UP = "attack_up"  # Seo S1
    ATTACK_DOWN = "attack_down"  # Sergey S2
    DEFENSE = "defense"  # Zinman S1, Philly S1 ?
    LETHALITY = "lethality"  # Jessie S1, Jasser S1, Alonso S1
    HEALTH = "health"

    # Sonya S1 somewhere here
    DAMAGE_DEALT_UP = "damage_dealt_up"
    DAMAGE_DEALT_DOWN = "damage_dealt_down"

    DAMAGE_TAKEN_UP = "damage_taken_up"
    DAMAGE_TAKEN_DOWN = "damage_taken_down"  # Sergey S1

    NORMAL_DAMAGE_UP = "normal_damage_up"  # Reina S1
    NORMAL_DAMAGE_UP_2 = "normal_damage_up_2"  # mm Volley skill
    NORMAL_DAMAGE_DOWN = "normal_damage_down"

    DODGE_NORMAL_DAMAGE = "dodge_normal_damage"

    # That would also take BASE but generate a skill dmg increase
    SKILL_DAMAGE_UP = "skill_damage_up"
    SKILL_DAMAGE_DOWN = "skill_damage_down"

    SKILL_DAMAGE = "skill_damage"

    # normal + skill together ? Norah S2 (ryo) this would be the same as base tho
    EXTRA_DAMAGE_UP = "extra_damage_up"
    EXTRA_DAMAGE_DOWN = "extra_damage_down"

    EXTRA_DAMAGE = "extra_damage"


@dataclass
class OnFightData:
    mode: FightMode
    troop_count: Kinded[int]


@dataclass
class OnNewRoundData:
    mode: FightMode
    luck: Luck
    round_index: int
    troop_count: Kinded[int]
    curses: defaultdict[int, List[Curse]]


@dataclass
class GetPreferredTargetData:
    mode: FightMode
    luck: Luck
    round_index: int
    attacker: TroopKind


@dataclass
class OnAttackData:
    mode: FightMode
    luck: Luck
    chance: float
    round_index: int
    attack_num: float
    attacks_by_kind: float
    attacks_on_kind: float
    attacks_on_target: float
    kind: TroopKind
    target: TroopKind
    curses: defaultdict[int, List[Curse]]


@dataclass
class GetMulData:
    mode: FightMode
    luck: Luck
    chance: float
    round_index: int
    attack_num: float
    attacks_by_kind: float
    attacks_on_kind: float
    attacks_on_target: float
    stage: DamageStage
    attacker: TroopKind
    defender: TroopKind
    curses: defaultdict[int, List[Curse]]


@dataclass
class GetSkillKillsData:
    mode: FightMode
    luck: Luck
    round_index: int
    attack_num: float
    attacks_by_kind: float
    attacks_on_kind: float
    attacks_on_target: float
    stage: DamageStage
    attacker: TroopKind
    defender: TroopKind
    base_kills: float
    coef: float
    curses: defaultdict[int, List[Curse]]


class Skill:
    name: Optional[str] = None

    _rng: SkillRng
    _activations: int
    _kills: int

    def __init__(self, rng: SkillRng = random):
        self._rng = rng
        self._activations = 0
        self._kills = 0

    def activations(self):
        return self._activations

    def kills(self):
        return self._kills

    def on_fight(self, data: OnFightData):
        pass

    def on_new_round(self, data: OnNewRoundData):
        pass

    def get_preferred_target(self, data: GetPreferredTargetData) -> Kinded[int]:
        return Kinded[int](
            infantry=0,
            lancers=0,
            marksmen=0,
        )

    def on_attack(self, data: OnAttackData) -> bool:
        return False

    def get_mul(self, data: GetMulData) -> float:
        return 0

    def get_skill_kills(self, data: GetSkillKillsData) -> float:
        return 0


class Curse:
    def get_mul(self, data: GetMulData) -> float:
        return 0


class SkillRng(Protocol):
    def random(self) -> float: ...


class HeroSkill(Skill):
    level: int

    def __init__(self, level: int, rng: SkillRng = random):
        super().__init__(rng)
        self.level = level


class SkillSet(Skill):
    name = "Fighter Skills"

    skills: List[Skill]

    def __init__(self, skills: List[Skill]):
        super().__init__()
        self.skills = skills

    def on_fight(self, data: OnFightData):
        for skill in self.skills:
            skill.on_fight(data=data)

    def on_new_round(self, data: OnNewRoundData):
        for skill in self.skills:
            skill.on_new_round(data=data)

    def get_preferred_target(self, data: GetPreferredTargetData) -> Kinded[int]:
        attack_chances: Kinded[int] = Kinded[int](
            infantry=0,
            lancers=0,
            marksmen=0,
        )

        for skill in self.skills:
            chances = skill.get_preferred_target(data=data)

            attack_chances.infantry += chances.infantry
            attack_chances.lancers += chances.lancers
            attack_chances.marksmen += chances.marksmen

        return attack_chances

    def on_attack(self, data: OnAttackData) -> bool:
        skip_attack = []
        for skill in self.skills:
            skip_attack.append(skill.on_attack(data=data))

        return any(skip_attack)

    def get_mul(self, data: GetMulData) -> float:
        mul_sum = 0
        for skill in self.skills:
            mul_sum += skill.get_mul(data=data)

        for curse in data.curses[data.round_index]:
            mul_sum += curse.get_mul(data=data)

        return 1 + mul_sum

    def get_dodge_mul(self, data: GetMulData):
        mul_sum = 0
        for skill in self.skills:
            mul_sum += skill.get_mul(data=data)

        return mul_sum

    def get_skill_kills(self, data: GetSkillKillsData) -> float:
        kills_sum = 0
        for skill in self.skills:
            kills_sum += skill.get_skill_kills(data=data)

        return kills_sum
