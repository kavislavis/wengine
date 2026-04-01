import math

from src.base import TroopKind, Kinded, FightMode, z_adjusted_probability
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

    def get_preferred_target(self, data: GetPreferredTargetData) -> Kinded[int]:
        if data.attacker == TroopKind.LANCERS:
            if data.mode == FightMode.CONVERGE:
                p = z_adjusted_probability(
                    trials=data.round_index + 1,
                    probability=0.2,
                    z_score=data.luck,
                )

                chance = math.ceil(p * 100)
                return Kinded[int](
                    infantry=0,
                    lancers=0,
                    marksmen=chance,
                )

            if self._rng.random() < 0.2:
                return Kinded[int](
                    infantry=0,
                    lancers=0,
                    marksmen=100,
                )

        return Kinded[int](
            infantry=0,
            lancers=0,
            marksmen=0,
        )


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
            if data.mode == FightMode.CONVERGE:
                p = z_adjusted_probability(
                    trials=data.attacks_by_kind,
                    probability=0.1,
                    z_score=data.luck,
                )

                return p

            if self._rng.random() < 0.1:
                return 1

        return 0
