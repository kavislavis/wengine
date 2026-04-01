from src.base import WidgetBuff
from src.skills import DamageStage


class DamageStageTable:
    # TROOPS
    infantry_t1 = DamageStage.TROOP_DAMAGE
    infantry_t7 = DamageStage.TROOP_DEFENSE

    lancers_t1 = DamageStage.TROOP_DAMAGE

    marksmen_t1 = DamageStage.TROOP_DAMAGE
    marksmen_t7 = (
        DamageStage.NORMAL_DAMAGE_UP_2
    )  # test_volley_1, test_volley2, need to test with Reina too

    # GEN 1
    bahiti_s1 = DamageStage.DAMAGE_TAKEN_DOWN
    bahiti_s2 = DamageStage.LETHALITY  # source: ryo

    jasser_s1 = DamageStage.LETHALITY

    jessie_s1 = DamageStage.LETHALITY
    jessie_s2 = DamageStage.DAMAGE_TAKEN_DOWN  # test_sergey_jessie_1/2

    sergey_s1 = DamageStage.DAMAGE_TAKEN_DOWN
    sergey_s2 = DamageStage.ATTACK_DOWN  # test_sergey_ling_1/2

    lumak_s1 = DamageStage.DAMAGE_DEALT_DOWN

    patrick_s1 = DamageStage.HEALTH
    patrick_s2 = DamageStage.ATTACK_UP  # test_seo_patrick

    seo_s1 = DamageStage.ATTACK_UP  # test_seo_patrick

    ling_s1 = DamageStage.ATTACK_DOWN  # test_sergey_ling_1/2

    molly_s1 = DamageStage.DAMAGE_TAKEN_DOWN  # test_molly_bahiti
    molly_s2 = DamageStage.SKILL_DAMAGE  # test_molly
    molly_s3 = DamageStage.LETHALITY  # test_molly_jasser

    jero_s1 = DamageStage.LETHALITY  # test_jero_jasser
    jero_s2 = DamageStage.ATTACK_UP  # test_jero_seo
    jero_s3 = DamageStage.DAMAGE_DEALT_UP  # test_bear_jero, test_bear_jero_flint

    # Not DAMAGE_DEALT_DOWN test_zinman_lumak
    # Not ATTACK_DOWN test_zinman_ling
    # Not DAMAGE_TAKEN_DOWN test_zinman_jessie
    # Not TROOP_DEFENSE test_zinman
    zinman_s1_def = DamageStage.DEFENSE
    zinman_s1_hp = DamageStage.HEALTH  # test_zinman_patrick
    zinman_s3 = DamageStage.LETHALITY

    nat_s1 = DamageStage.DAMAGE_TAKEN_DOWN  # test_nat_bahiti
    nat_s2 = DamageStage.ATTACK_UP  # test_nat_seo
    nat_s3 = DamageStage.LETHALITY  # test_nat_jasser

    # GEN 2
    flint_s1 = DamageStage.DAMAGE_DEALT_UP  # test_bear_jero_flint
    flint_s2 = DamageStage.ATTACK_UP
    flint_s3 = DamageStage.LETHALITY

    philly_s1_atk = DamageStage.ATTACK_UP
    philly_s1_def = DamageStage.DEFENSE
    philly_s2 = DamageStage.SKILL_DAMAGE
    philly_s3 = DamageStage.DAMAGE_TAKEN_DOWN  # test_philly_bahiti

    alonso_s1 = DamageStage.LETHALITY  # source: kavislavis bear
    alonso_s2 = DamageStage.DAMAGE_DEALT_DOWN  # test_alonso_lumak
    alonso_s3 = DamageStage.SKILL_DAMAGE

    # GEN 3
    logan_s1 = (
        DamageStage.ATTACK_DOWN
    )  # test_logan_ling, todo YOYO: question: why Logan S1 affects only if there's infantry?
    logan_s2 = DamageStage.DAMAGE_TAKEN_DOWN  # test_logan_bahiti
    logan_s3 = DamageStage.HEALTH

    mia_s1_curse = DamageStage.DAMAGE_TAKEN_UP
    mia_s2 = DamageStage.SKILL_DAMAGE
    mia_s3 = DamageStage.DAMAGE_TAKEN_DOWN

    greg_s1 = DamageStage.DAMAGE_DEALT_UP  # test_greg_flint, test_bear_jero_flint
    greg_s2 = DamageStage.DAMAGE_DEALT_DOWN  # test with lumak someday
    greg_s3 = DamageStage.HEALTH

    # GEN 4
    ahmose_s1 = DamageStage.DAMAGE_TAKEN_DOWN  # test with TROOP multipliers
    ahmose_s2 = DamageStage.DAMAGE_DEALT_UP  #
    ahmose_s3_inf = DamageStage.DAMAGE_DEALT_UP  # mentions extra damage tho
    ahmose_s3_target = DamageStage.DAMAGE_TAKEN_UP

    reina_s1 = DamageStage.NORMAL_DAMAGE_UP
    reina_s2_dodge = DamageStage.DODGE_NORMAL_DAMAGE
    reina_s3 = DamageStage.SKILL_DAMAGE  # todo: pls test what 200% means

    lynn_s1 = DamageStage.LETHALITY  # test_lynn_jessie
    lynn_s2 = DamageStage.DAMAGE_DEALT_DOWN  # test with lumak please
    lynn_s3 = DamageStage.ATTACK_UP

    # reina_s1 = DamageStage.NORMAL_DAMAGE_ABSORB
    #
    # wu_s1_normal = DamageStage.NORMAL_DAMAGE_ABSORB
    # wu_s1_skill = DamageStage.SKILL_DAMAGE_ABSORB
    # wu_s2 = DamageStage.BASE_LETHALITY_HEALTH  # no idea
    # wu_s3 = DamageStage.SKILL_DAMAGE_ABSORB
    #
    # bradley_s2 = DamageStage.TROOPS_DAMAGE_ABSORB  # wos nerds elandion


class WidgetBuffTable:
    jero = WidgetBuff.RALLY_ATTACK
    nat = WidgetBuff.RALLY_LETHALITY
    molly = WidgetBuff.GARRISON_LETHALITY
    zinman = WidgetBuff.GARRISON_ATTACK

    flint = WidgetBuff.GARRISON_ATTACK
    philly = WidgetBuff.GARRISON_HEALTH
    alonso = WidgetBuff.RALLY_LETHALITY

    logan = WidgetBuff.GARRISON_DEFENSE
    mia = WidgetBuff.RALLY_ATTACK
    greg = WidgetBuff.RALLY_HEALTH

    ahmose = WidgetBuff.GARRISON_HEALTH
    reina = WidgetBuff.RALLY_LETHALITY
    lynn = WidgetBuff.GARRISON_LETHALITY
