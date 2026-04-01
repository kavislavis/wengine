from typing import Optional

from src.base import TroopKind
from src.skills import Skill, GetMulData, GetPreferredTargetData
from src.tables import DamageStageTable


class InfantryT1Skill(Skill):
    name = "Master Brawler"

    def get_mul(self, data: GetMulData) -> float:
        if (
            data.stage == DamageStageTable.infantry_t1
            and data.attacker == TroopKind.INFANTRY
            and data.defender == TroopKind.LANCERS
        ):
            return 0.1

        return 0


class InfantryT7Skill(Skill):
    name = "Bands of Steel"

    def get_mul(self, data: GetMulData) -> float:
        if (
            data.stage == DamageStageTable.infantry_t7
            and data.attacker == TroopKind.LANCERS
            and data.defender == TroopKind.INFANTRY
        ):
            return 0.1

        return 0


class LancersT1Skill(Skill):
    name = "Charge"

    def get_mul(self, data: GetMulData) -> float:
        if (
            data.stage == DamageStageTable.lancers_t1
            and data.attacker == TroopKind.LANCERS
            and data.defender == TroopKind.MARKSMEN
        ):
            return 0.1

        return 0


class LancersT7Skill(Skill):
    name = "Ambusher"

    def get_preferred_target(self, data: GetPreferredTargetData) -> Optional[TroopKind]:
        if data.attacker == TroopKind.LANCERS:
            if self._rng.random() < 0.2:
                return TroopKind.MARKSMEN

        return None


class MarksmenT1Skill(Skill):
    name = "Ranged Strike"

    def get_mul(self, data: GetMulData) -> float:
        if (
            data.stage == DamageStageTable.marksmen_t1
            and data.attacker == TroopKind.MARKSMEN
            and data.defender == TroopKind.INFANTRY
        ):
            return 0.1

        return 0


class MarksmenT7Skill(Skill):
    name = "Volley"

    def get_mul(self, data: GetMulData) -> float:
        if (
            data.stage == DamageStageTable.marksmen_t7
            and data.attacker == TroopKind.MARKSMEN
        ):
            if self._rng.random() < 0.1:
                return 1

        return 0
