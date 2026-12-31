---
id: adversary.le-matya
type: adversary
title: Le-matya
summary: "A Vulcan predator with venomous claws that defends its feeding site and stalks prey through broken terrain."
source: Personal Bestiary / Additional wildlife and anomalous encounters
audience: gm
glossary: false
stats:
  keywords:
  - Elite
  - Wildlife
  - Predator
  - Venomous
  defense: 10
  health: 9
  major: 18
  severe: 24
  competence: 4
  save: d8
  attacks:
  - name: Claws
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +6 Wound
    range: Engaged
    damage_bonus: 6
    damage_type: Wound
  abilities:
  - heading: Ambush predator · Passive.
    text: Gain +2 Competence to stalk prey through broken terrain. Resolve surprise
      normally.
    section: Passive abilities
    activation: passive
  - heading: Venomous claws · Passive.
    text: A claw hit that deals at least one Wound inflicts a venom Affliction. Suffer
      1 Wound at the end of each round while affected. Save Ends, Vitality against
      Tenacity 5. Effective antivenom ends the Affliction. Use ordinary duplicate
      Condition rules. Outside combat announce the next interval in advance.
    section: Passive abilities
    activation: passive
  - heading: Withdraw · 1 Threat.
    text: After a target retreats, the animal may use an available nearby hiding place
      to break sight. It must be able to reach the hiding place using its remaining
      movement. Tracks and other evidence remain.
    section: Threat abilities
    activation: threat
    threat_cost: 1
  category: Elite
  health_basis: fixed
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  - rule.threat
---

# Le-matya

*Elite · Wildlife · Predator · Venomous*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 10 | 9 | 18 | 24 | +4 | d8 |

**Motivation.** Defend a feeding site and avoid injury.

The le-matya is a predator of Vulcan. Its venomous claws pose a danger even to animals that survive the initial confrontation.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.le-matya::/stats/attacks/@name=Claws/name}} | {{value:adversary.le-matya::/stats/attacks/@name=Claws/roll}} | {{value:adversary.le-matya::/stats/attacks/@name=Claws/on_hit}} | {{value:adversary.le-matya::/stats/attacks/@name=Claws/range}} |

#### Passive abilities

**{{value:adversary.le-matya::/stats/abilities/@heading=Ambush%20predator%20%C2%B7%20Passive./heading}}** {{value:adversary.le-matya::/stats/abilities/@heading=Ambush%20predator%20%C2%B7%20Passive./text}}

**{{value:adversary.le-matya::/stats/abilities/@heading=Venomous%20claws%20%C2%B7%20Passive./heading}}** {{value:adversary.le-matya::/stats/abilities/@heading=Venomous%20claws%20%C2%B7%20Passive./text}}

#### Threat abilities

**{{value:adversary.le-matya::/stats/abilities/@heading=Withdraw%20%C2%B7%201%20Threat./heading}}** {{value:adversary.le-matya::/stats/abilities/@heading=Withdraw%20%C2%B7%201%20Threat./text}}

#### GM guidance

Point out the fresh kill before the animal attacks. A route that leaves the carcass undisturbed gives the crew a way past.
