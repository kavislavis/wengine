# WoS battle engine

An independent reimplementation inspired by Ryo's engine, the original version
had so much state and mutability that it seemed impossible to extend to achieve
what I wanted, hence the rewrite.

The project at some point turned into its own spaghetti bowl when it shifted to
being an attack chance calculator for skill converging. At commit `e4cb116` it's
actually a much cleaner to read version for discovering fight fundamentals.

## Quick links for what's most useful

* [main_rally.py](src/bin/permutations/main_rally.py) for running permutations
for rallies/garrisons (never ran garrison, no idea if it works)
* [main_solo.py](src/bin/permutations/main_solo.py) potentially for Lab/beasts
* [tables.py](src/tables.py) damage stage table. Ahmose S3 is incorrect. Not all
skills tested
* [test_pvp.py](test/test_pvp.py) mostly single turn tests that show which
skills add with each other

## Key ideas

Apart from subjectively being a better design for collaborative work, there are
mainly two big things the project was intended for: documenting test cases and
adding skill converging.

### Single turn tests

This is not brand new, I only realized this was possible after seeing one of
Ryo's messages on discord claiming he tested a skill based on a one-troop
difference, but I turned it into a documented, structured series.
`test/test_pvp.py` mostly contains tests that only have one turn and prove
whether skills add or multiply based on a ~0.1 troop difference (which rounds to
a whole troop in the report).

This should be the only way to test defensive skills, and is sometimes a much
nicer way to test chance skills or ones that trigger on turns 4-6 and are
impossible to test precisely on bear.

If a test has an `assert` statement, then this means I reproduced the same test
with the same stats in the report and got the resulting number of survivors or
skill activations as hardcoded in the test case

The process for coming up with a new test is simple: for two farm accounts and
their troop stats, by using the simulator it is possible to find a specific
combination (e.g., 13 troops on one side, 870 on the other) that would result in
at least 1 survivor difference in the report depending on if the tested skills
add or multiply with each other. Then it's just a matter of doing the actual
test in-game and adding a new test case.

### Skill converging

The basic principle is to convert chance-based skills into constant buffs, e.g.,
a 40% chance for a 50% lethality up becomes a constant Jessie-like 20% lethality
buff.

The fun part is converging attack-based skills like Greg S1 or Mia S1, and doing
it in combination with Ambusher. At some point a toy battle engine turned into
an attack chance and damage distribution calculator, but I think the idea behind
what the code does is right. At least the results of running permutations with
skill converging seem believable.

What this gives is significantly lowers the number of permutations needed to
test lead and joiner hero combinations, in an attempt to find the best
performing setup for a hero generation.

Attacker: Jero - Mia/Reina - Alonso/Greg<br>
Defender: Ahmose - Philly - Lynn with 4x Patrick<br>
1.2M troops with some stats from one of our SFCs

![permutations_img.png](permutations_img.png)

## Key takeaways

What I found while developing:

* Ahmose is absolute garbage of a hero
* Reina is not at all as great as what people say. Use Mia
* Greg is actually a joiner in Gen3 (only adds with itself and Jero S3, on paper
it should be a 17.78% increase vs 16.67% with a third Jessie/Seo/Patrick buff).

## What's missing

### Gwen

I only got to gen 4. No desire to add gen 5 as I'm probably quitting the game
soon. The simulator is not Gwen-ready (and Ahmose S3 2nd part-ready neither). I
had never expected a consumable curse to be a thing. It seemingly can be added
with an ugly workaround, but ideally there must be a separate step for damage
application on the target, which would also return the number of kills.

### Ahmose

Ahmose S1 was proved to trigger on turns 5 & 10, which differs from the skill
activations in the report. Sim does turns 4 & 9.

Ahmose S3 1st part multiplies with S2, sim adds them.

Ahmose S3 2nd part is not implemented just as Gwen S1.

### Gen5+

Only gen 1-4 heroes are here


## Credits

[Ryo's engine](https://github.com/ryo-HIT-1589/wos-simulator)

If you found this repository and you're somehow not part of 
[WoS Nerds](https://discord.com/invite/BW288dNExX), then not joining them
immediately is considered a crime. 


## License

Unless otherwise noted, the original code in this repository is licensed under
the [MIT License](LICENSE).

[2976] kiro
