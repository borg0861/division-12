---
id: adversary.gorn-hatchling
type: adversary
title: Gorn hatchling
summary: "A juvenile Gorn that pursues movement through accessible vents and service passages."
source: Personal Bestiary / Gorn encounters
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Gorn
  - Juvenile
  - Pursuit
  defense: 9
  health: 5
  major: 16
  severe: 22
  competence: 2
  save: d6
  attacks:
  - name: Bite
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +4 Wound
    range: Engaged
    damage_bonus: 4
    damage_type: Wound
  abilities:
  - heading: Small passages · Passive.
    text: Use vents and service gaps large enough for the hatchling. Give the crew
      audible or visible signs of movement. A sealed partition blocks the route.
    section: Passive abilities
    activation: passive
  - heading: Double back · 1 Threat.
    text: After losing sight of a target, turn toward another open branch at the next
      junction. Reveal a clue to the new route. The hatchling must travel the distance
      normally.
    section: Threat abilities
    activation: threat
    threat_cost: 1
  category: Standard
  health_basis: fixed
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  - rule.threat
---

# Gorn hatchling

*Standard · Gorn · Juvenile · Pursuit*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Motivation.** Follow movement through the service passages.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.gorn-hatchling::/stats/attacks/@name=Bite/name}} | {{value:adversary.gorn-hatchling::/stats/attacks/@name=Bite/roll}} | {{value:adversary.gorn-hatchling::/stats/attacks/@name=Bite/on_hit}} | {{value:adversary.gorn-hatchling::/stats/attacks/@name=Bite/range}} |

#### Passive abilities

**{{value:adversary.gorn-hatchling::/stats/abilities/@heading=Small%20passages%20%C2%B7%20Passive./heading}}** {{value:adversary.gorn-hatchling::/stats/abilities/@heading=Small%20passages%20%C2%B7%20Passive./text}}

#### Threat abilities

**{{value:adversary.gorn-hatchling::/stats/abilities/@heading=Double%20back%20%C2%B7%201%20Threat./heading}}** {{value:adversary.gorn-hatchling::/stats/abilities/@heading=Double%20back%20%C2%B7%201%20Threat./text}}

#### GM guidance

Give the crew a deck plan and a chance to reroute traffic. Decoys, pressure doors and evacuation are all viable. A bite inflicts the listed injury. No additional reproductive or infection rule is assumed.
