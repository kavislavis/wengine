from collections import defaultdict
from typing import Any, List

from src.base import TroopKind
from src.skills import Skill, DamageStage


class InfantryT1Skill(Skill):
    name = "Master Brawler"

    def get_mul(
        self,
        round_index: int,
        stage: DamageStage,
        attacker: TroopKind,
        defender: TroopKind,
        curses: defaultdict[int, List[Any]],
    ):
        if (
            stage == DamageStage.TROOP_DAMAGE
            and attacker == TroopKind.INFANTRY
            and defender == TroopKind.LANCERS
        ):
            return 0.1

        return 0


class InfantryT7Skill(Skill):
    name = "Bands of Steel"

    def get_mul(
        self,
        round_index: int,
        stage: DamageStage,
        attacker: TroopKind,
        defender: TroopKind,
        curses: defaultdict[int, List[Any]],
    ):
        if (
            stage == DamageStage.TROOP_DEFENSE
            and attacker == TroopKind.LANCERS
            and defender == TroopKind.INFANTRY
        ):
            return 0.1

        return 0


class LancersT1Skill(Skill):
    name = "Charge"

    def get_mul(
        self,
        round_index: int,
        stage: DamageStage,
        attacker: TroopKind,
        defender: TroopKind,
        curses: defaultdict[int, List[Any]],
    ):
        if (
            stage == DamageStage.TROOP_DAMAGE
            and attacker == TroopKind.LANCERS
            and defender == TroopKind.MARKSMEN
        ):
            return 0.1

        return 0


class MarksmenT1Skill(Skill):
    name = "Ranged Strike"

    def get_mul(
        self,
        round_index: int,
        stage: DamageStage,
        attacker: TroopKind,
        defender: TroopKind,
        curses: defaultdict[int, List[Any]],
    ):
        if (
            stage == DamageStage.TROOP_DAMAGE
            and attacker == TroopKind.MARKSMEN
            and defender == TroopKind.INFANTRY
        ):
            return 0.1

        return 0
