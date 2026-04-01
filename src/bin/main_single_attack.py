from src.base import TroopKind, SkillSet
from src.fight import calculate_skill_kills
from src.heroes.reina import ReinaS1
from src.heroes.wayne import WayneS1


def main():
    # Wayne S1 + Reina S1
    kills = calculate_skill_kills(
        round_index=3,
        kind=TroopKind.LANCERS,
        target=TroopKind.INFANTRY,
        attacker_skills=SkillSet(
            [
                ReinaS1(1),
                WayneS1(1),
                # MarksmenT1Skill(),  # just an example
            ]
        ),
        defender_skills=SkillSet([]),
        base_kills=278654,
    )

    print(kills)


if __name__ == "__main__":
    main()
