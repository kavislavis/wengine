from collections import defaultdict
from typing import Any, List

from src.base import TroopKind
from src.skills import Skill, DamageStage, GetMulData


class InfantryT1Skill(Skill):
    name = "Master Brawler"

    def get_mul(self, data: GetMulData) -> float:
        if (
            data.stage == DamageStage.TROOP_DAMAGE
            and data.attacker == TroopKind.INFANTRY
            and data.defender == TroopKind.LANCERS
        ):
            return 0.1

        return 0


class InfantryT7Skill(Skill):
    name = "Bands of Steel"

    def get_mul(self, data: GetMulData) -> float:
        if (
            data.stage == DamageStage.TROOP_DEFENSE
            and data.attacker == TroopKind.LANCERS
            and data.defender == TroopKind.INFANTRY
        ):
            return 0.1

        return 0


class LancersT1Skill(Skill):
    name = "Charge"

    def get_mul(self, data: GetMulData) -> float:
        if (
            data.stage == DamageStage.TROOP_DAMAGE
            and data.attacker == TroopKind.LANCERS
            and data.defender == TroopKind.MARKSMEN
        ):
            return 0.1

        return 0


class MarksmenT1Skill(Skill):
    name = "Ranged Strike"

    def get_mul(self, data: GetMulData) -> float:
        if (
            data.stage == DamageStage.TROOP_DAMAGE
            and data.attacker == TroopKind.MARKSMEN
            and data.defender == TroopKind.INFANTRY
        ):
            return 0.1

        return 0
