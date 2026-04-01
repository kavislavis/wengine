from src.base import Troop
from src.troop_skills import InfantryT1Skill, LancersT1Skill, MarksmenT1Skill, InfantryT7Skill

_inf_t1 = (InfantryT1Skill,)
_lnc_t1 = (LancersT1Skill,)
_mm_t1 = (MarksmenT1Skill,)

_inf_t7 = (InfantryT1Skill, InfantryT7Skill)

# 42900
InfantryBear = Troop(attack=63, defense=10, lethality=10, health=83.344, skills=_inf_t1)

InfantryT1 = Troop(attack=63, defense=10, lethality=10, health=189, skills=_inf_t1)
LancersT1 = Troop(attack=189, defense=10, lethality=10, health=63, skills=_lnc_t1)
MarksmenT1 = Troop(attack=252, defense=10, lethality=10, health=47, skills=_mm_t1)

MarksmenT6 = Troop(attack=974, defense=10, lethality=10, health=183, skills=_mm_t1)
LancersT6 = Troop(attack=730, defense=10, lethality=10, health=243, skills=_lnc_t1)

InfantryT8 = Troop(attack=339, defense=10, lethality=10, health=1017, skills=_inf_t7)
LancersT8 = Troop(attack=1017, defense=10, lethality=10, health=339, skills=_lnc_t1)
MarksmenT8 = Troop(attack=1356, defense=10, lethality=10, health=254, skills=_mm_t1)

InfantryT9 = Troop(attack=400, defense=10, lethality=10, health=1200, skills=_inf_t7)
LancersT9 = Troop(attack=1200, defense=10, lethality=10, health=400, skills=_lnc_t1)
MarksmenT9 = Troop(attack=1600, defense=10, lethality=10, health=300, skills=_mm_t1)
