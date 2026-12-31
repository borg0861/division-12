---
id: rule.foundation-16-7-technological-adaptation
type: rule
title: Technological adaptation
summary: "Track adaptation using the specified trigger and clock; resolve the triggering Action first and advance at most once per attack Action."
source: Foundations §16.7
audience: both
glossary: true
---

# Technological adaptation

Each adaptive ability specifies a trigger, a clock size and an effect when the clock fills. Resolve the triggering Action before marking progress. An attack Action advances the clock at most once, regardless of the number of hits or targets. Use the same clock size for subsequent adaptations unless the ability says otherwise.

#### Borg adaptive shielding

Connected drones share their progress and completed adaptations. After an attack Action deals damage to at least one connected drone with an Energy weapon, fill one segment for that energy configuration. Count actual damage, including a Minor injury on a miss. Damage prevented entirely contributes nothing.

| Energy configuration encountered | Damaging Actions needed |
|---|---:|
| Initial configuration | 3 |
| First new modulation | 2 |
| Each subsequent new modulation | 1 |

When the clock fills, all connected drones become immune to that configuration. The attack that completed the clock dealt its damage. Later attacks using that configuration deal none, even on an ordinary miss. Changing shooters or targets does not bypass the adaptation. Returning to a previously defeated configuration does not restore its effectiveness.

**Countermeasures.** Borg energy adaptation applies only to attacks with the Energy keyword, including energized melee attacks that carry it. Projectile attacks, unarmed strikes and ordinary melee weapons bypass this adaptation unless another ability protects against them. A successful technical test can remodulate a phaser. Developing continuously varying frequencies may take a task clock. Electronic warfare can disrupt the link that shares adaptations. Resolve unusual artifacts according to their properties.

**Example.** Four officers fire identical phasers at different drones. If the first three Actions each cause damage, the fourth officer faces an immune target before firing. Describe the shield response so the player can choose a different approach.

**Borg vessels.** Use the same 3/2/1 sequence for adaptive ships. Finish the entire salvo before advancing adaptation. A damaging Energy attack against the vessel’s Shields, Armor or Hull counts. A single damaging phaser volley advances the clock once even if six banks hit. Adaptation to phasers leaves torpedoes effective. Resolve eligible weapons in a mixed salvo individually. A fully adapted energy-only attack deals no damage even on a miss. Use [§14.9](ref:rule.foundation-14-9-example-vessel-abilities) for redundancy and [§19.5](ref:rule.foundation-19-5-inherent-starframe-traits) for regeneration.

**Mixed salvo misses.** If every weapon misses a Borg vessel and the shared Minor injury deals damage, advance adaptation once if the salvo included an Energy configuration the vessel has yet to defeat. If all Energy configurations are already defeated, an eligible Projectile can still inflict the single Minor injury without advancing adaptation. No damage means no progress, including when mitigation prevents the injury.
