from src.base import DamageStage


class DamageStageTable:
    # GEN 1
    bahiti_s1 = DamageStage.DAMAGE_TAKEN_DOWN
    bahiti_s2 = DamageStage.LETHALITY  # source: ryo https://discord.com/channels/1263093052315009158/1293355466163880038/1413695722229858364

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
    molly_s2 = DamageStage.DAMAGE_DEALT_UP  #  test_molly, test_molly_seo_1/2, todo: unique dmg up for now
    molly_s3 = DamageStage.LETHALITY  # test_molly, test_molly_seo_1/2, test_molly_jasser

    # bahiti_s1 = DamageStage.BASE_TAKEN_DAMAGE_ABSORB
    # # Adds with Jessie, source: ryo https://discord.com/channels/1263093052315009158/1293355466163880038/1413695722229858364
    # bahiti_s2 = DamageStage.BASE_LETHALITY_HEALTH
    #
    # jasser_s1 = DamageStage.BASE_LETHALITY_HEALTH
    #
    # jessie_s1 = DamageStage.BASE_LETHALITY_HEALTH
    # jessie_s2 = DamageStage.BASE_ATTACK_DEFENSE
    #
    # seo_s1 = DamageStage.BASE_ATTACK_DEFENSE
    #
    # reina_s1 = DamageStage.NORMAL_DAMAGE_ABSORB
    #
    # sergey_s1 = DamageStage.BASE_TAKEN_DAMAGE_ABSORB
    # sergey_s2 = DamageStage.BASE_ATTACK_DEFENSE
    #
    # patrick_s1 = DamageStage.BASE_LETHALITY_HEALTH
    # # Adds with Seo, source: YOLO https://discord.com/channels/1263093052315009158/1263093052872986707/1452630109134651423
    # patrick_s2 = DamageStage.BASE_ATTACK_DEFENSE
    #
    # lumak_s1 = DamageStage.BASE_DEALT_DAMAGE_ABSORB
    #
    # wu_s1_normal = DamageStage.NORMAL_DAMAGE_ABSORB
    # wu_s1_skill = DamageStage.SKILL_DAMAGE_ABSORB
    # wu_s2 = DamageStage.BASE_LETHALITY_HEALTH  # no idea
    # wu_s3 = DamageStage.SKILL_DAMAGE_ABSORB
    #
    # bradley_s2 = DamageStage.TROOPS_DAMAGE_ABSORB  # wos nerds elandion

# Jessie S2
# Sergey S2
# Lumak S1
