import random
from collections import defaultdict
from enum import StrEnum
from typing import Protocol, List, Optional, Any

from src.base import Kinded, TroopKind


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
    NORMAL_DAMAGE_DOWN = "normal_damage_down"

    # That would also take BASE but generate a skill dmg increase
    SKILL_DAMAGE_UP = "skill_damage_up"
    SKILL_DAMAGE_DOWN = "skill_damage_down"

    SKILL_DAMAGE = "skill_damage"

    # normal + skill together ? Norah S2 (ryo) this would be the same as base tho
    EXTRA_DAMAGE_UP = "extra_damage_up"
    EXTRA_DAMAGE_DOWN = "extra_damage_down"

    EXTRA_DAMAGE = "extra_damage"


class Skill:
    name: str

    _activations: int
    _kills: int

    def __init__(self):
        self._activations = 0
        self._kills = 0

    def activations(self):
        return self._activations

    def kills(self):
        return self._kills

    def on_fight(self, troop_count: Kinded[int]):
        pass

    def on_new_round(
        self,
        round_index: int,
        troop_count: Kinded[int],
        curses: defaultdict[int, List[Any]],
    ):
        pass

    def get_preferred_target(self, attacker: TroopKind) -> Optional[TroopKind]:
        return None

    def is_stunned(self, round_index: int, kind: TroopKind) -> bool:
        return False

    def activate_stuns(
        self,
        round_index: int,
        attacker: TroopKind,
        defender: TroopKind,
    ):
        pass

    def on_attack(
        self,
        round_index: int,
        kind: TroopKind,
        target: TroopKind,
        curses: defaultdict[int, List[Any]],
    ):
        pass

    def get_mul(
        self,
        round_index: int,
        stage: DamageStage,
        attacker: TroopKind,
        defender: TroopKind,
        curses: defaultdict[int, List[Any]],
    ) -> float:
        return 0

    def get_skill_kills(
        self,
        round_index: int,
        stage: DamageStage,
        attacker: TroopKind,
        defender: TroopKind,
        base_kills: float,
        coef: float,
        curses: defaultdict[int, List[Any]],
    ) -> float:
        return 0

    # def get_skill_dodged(
    #     self,
    #     round_index: int,
    #     stage: DamageStage,
    #     attacker: TroopKind,
    #     defender: TroopKind,
    #     base_kills: float,
    # ) -> float:
    #     return 0


class SkillRng(Protocol):
    def random(self) -> float: ...


class HeroSkill(Skill):
    level: int
    _rng: SkillRng

    def __init__(self, level: int, rng: SkillRng = random):
        super().__init__()
        self.level = level
        self._rng = rng


class SkillSet(Skill):
    name = "Fighter Skills"

    skills: List[Skill]

    def __init__(self, skills: List[Skill]):
        super().__init__()
        self.skills = skills

    def on_fight(self, troop_count: Kinded[int]):
        for skill in self.skills:
            skill.on_fight(troop_count=troop_count)

    def on_new_round(
        self,
        round_index: int,
        troop_count: Kinded[int],
        curses: defaultdict[int, List[Any]],
    ):
        for skill in self.skills:
            skill.on_new_round(
                round_index=round_index,
                troop_count=troop_count,
                curses=curses,
            )

    def get_preferred_target(self, attacker: TroopKind) -> Optional[TroopKind]:
        for skill in self.skills:
            if target := skill.get_preferred_target(attacker):
                return target

        return None

    def is_stunned(self, round_index: int, kind: TroopKind) -> bool:
        for skill in self.skills:
            if skill.is_stunned(round_index=round_index, kind=kind):
                return True

        return False

    def activate_stuns(
        self,
        round_index: int,
        attacker: TroopKind,
        defender: TroopKind,
    ):
        for skill in self.skills:
            skill.activate_stuns(
                round_index=round_index,
                attacker=attacker,
                defender=defender,
            )

    def on_attack(
        self,
        round_index: int,
        kind: TroopKind,
        target: TroopKind,
        curses: defaultdict[int, List[Any]],
    ):
        for skill in self.skills:
            skill.on_attack(
                round_index=round_index,
                kind=kind,
                target=target,
                curses=curses,
            )

    def get_mul(
        self,
        round_index: int,
        stage: DamageStage,
        attacker: TroopKind,
        defender: TroopKind,
        curses: defaultdict[int, List[Any]],
    ):
        mul_sum = 0
        for skill in self.skills:
            mul_sum += skill.get_mul(
                round_index=round_index,
                stage=stage,
                attacker=attacker,
                defender=defender,
                curses=curses,
            )

        return 1 + mul_sum

    def get_skill_kills(
        self,
        round_index: int,
        stage: DamageStage,
        attacker: TroopKind,
        defender: TroopKind,
        base_kills: float,
        coef: float,
        curses: defaultdict[int, List[Any]],
    ) -> float:
        kills_sum = 0
        for skill in self.skills:
            kills_sum += skill.get_skill_kills(
                round_index=round_index,
                stage=stage,
                attacker=attacker,
                defender=defender,
                base_kills=base_kills,
                coef=coef,
                curses=curses,
            )

        return kills_sum

    # def get_skill_dodged(
    #     self,
    #     round_index: int,
    #     stage: DamageStage,
    #     attacker: TroopKind,
    #     defender: TroopKind,
    #     base_kills: float,
    # ):
    #     dodged_sum = 0
    #     for skill in self.skills:
    #         dodged_sum += skill.get_skill_dodged(
    #             round_index=round_index,
    #             stage=stage,
    #             attacker=attacker,
    #             defender=defender,
    #             base_kills=base_kills,
    #         )
    #
    #     return dodged_sum
