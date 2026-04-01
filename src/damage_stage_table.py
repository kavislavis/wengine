from src.base import DamageStage


class DamageStageTable:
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
    molly_s2 = DamageStage.DAMAGE_DEALT_UP  #  test_molly, test_molly_seo
    molly_s3 = DamageStage.LETHALITY  # test_molly_jasser

    jero_s1 = DamageStage.LETHALITY  # test_jero_jessie
    jero_s2 = DamageStage.ATTACK_UP  # test_jero_seo
    jero_s3 = DamageStage.DAMAGE_DEALT_UP  # untested, that's like impossible

    # reina_s1 = DamageStage.NORMAL_DAMAGE_ABSORB
    #
    # wu_s1_normal = DamageStage.NORMAL_DAMAGE_ABSORB
    # wu_s1_skill = DamageStage.SKILL_DAMAGE_ABSORB
    # wu_s2 = DamageStage.BASE_LETHALITY_HEALTH  # no idea
    # wu_s3 = DamageStage.SKILL_DAMAGE_ABSORB
    #
    # bradley_s2 = DamageStage.TROOPS_DAMAGE_ABSORB  # wos nerds elandion
