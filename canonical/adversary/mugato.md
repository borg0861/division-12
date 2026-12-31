---
id: adversary.mugato
type: adversary
title: Mugato
summary: "A powerful climbing animal with a venomous bite that protects its troop and may drive intruders away."
source: Personal Bestiary / Wildlife
audience: gm
glossary: false
stats:
  keywords:
  - Elite
  - Wildlife
  - Protective
  - Venomous
  defense: 10
  health: 9
  major: 18
  severe: 24
  competence: 4
  save: d8
  attacks:
  - name: Bite
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +6 Wound
    range: Engaged
    damage_bonus: 6
    damage_type: Wound
  abilities:
  - heading: Climber · Passive.
    text: The mugato can use branches, ledges and sturdy overhead supports as ordinary
      routes where they can bear its weight. Apply normal movement limits.
    section: Passive abilities
    activation: passive
  - heading: Venomous bite · Passive.
    text: When a bite inflicts at least one Wound after mitigation, apply Mugato Venom.
      A miss never delivers venom.
    section: Passive abilities
    activation: passive
  - heading: Drive back · 1 Threat.
    text: After a melee hit, drive the target one zone away from the troop if an open
      route exists. This movement cannot force the target into a lethal hazard.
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

# Mugato

*Elite · Wildlife · Protective · Venomous*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 10 | 9 | 18 | 24 | +4 | d8 |

**Motivation.** Free the juvenile and get the troop to safety.

Mugatos are large, ape-like animals with prominent horns. Starfleet has encountered them on worlds far from their native habitat, where poaching contributed to the species’ endangered status.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.mugato::/stats/attacks/@name=Bite/name}} | {{value:adversary.mugato::/stats/attacks/@name=Bite/roll}} | {{value:adversary.mugato::/stats/attacks/@name=Bite/on_hit}} | {{value:adversary.mugato::/stats/attacks/@name=Bite/range}} |

#### Passive abilities

**{{value:adversary.mugato::/stats/abilities/@heading=Climber%20%C2%B7%20Passive./heading}}** {{value:adversary.mugato::/stats/abilities/@heading=Climber%20%C2%B7%20Passive./text}}

**{{value:adversary.mugato::/stats/abilities/@heading=Venomous%20bite%20%C2%B7%20Passive./heading}}** {{value:adversary.mugato::/stats/abilities/@heading=Venomous%20bite%20%C2%B7%20Passive./text}}

#### Threat abilities

**{{value:adversary.mugato::/stats/abilities/@heading=Drive%20back%20%C2%B7%201%20Threat./heading}}** {{value:adversary.mugato::/stats/abilities/@heading=Drive%20back%20%C2%B7%201%20Threat./text}}

#### Afflictions

**Mugato Venom · Affliction.** At the end of each round suffer 1 Wound while affected. Save Ends, Vitality against Tenacity 5. Use normal end-of-activation saves. A successful save before the first tick prevents it. Outside combat the GM announces a meaningful interval before advancing the effect. Effective treatment with an appropriate antidote ends the Affliction. Clearing the venom leaves existing injuries for normal recovery. Repeated bites follow the ordinary duplicate Condition rule.

#### GM guidance

A wounded [mugato](https://www.startrek.com/news/below-deck-with-lower-decks-you-say-mugato-i-say-gumato) guards a trapped juvenile. Give the crew signs of a snare and a route to its controls. Releasing the juvenile and leaving a safe path for both animals ends the immediate conflict.
