---
id: adversary.giant-burrowing-arthropod
type: adversary
title: Giant burrowing arthropod
summary: "An original burrowing species drawn to vibrations resembling a nesting site; changing the signal may avert conflict."
source: Personal Bestiary / Additional wildlife and anomalous encounters
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Wildlife
  - Burrowing
  - Original species
  defense: 9
  health: 5
  major: 16
  severe: 22
  competence: 2
  save: d6
  attacks:
  - name: Mandibles
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +4 Wound
    range: Engaged
    damage_bonus: 4
    damage_type: Wound
  abilities:
  - heading: Burrow · Passive.
    text: Move through loose soil as an ordinary route. Solid decking and intact rock
      block movement. Ridges of displaced soil reveal the route.
    section: Passive abilities
    activation: passive
  - heading: Clamp · Action.
    text: Use a normal grapple in place of a bite. Switching off the vibration or
      moving its source gives the animal a reason to let go.
    section: Actions
    activation: action
  category: Standard
  health_basis: fixed
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
---

# Giant burrowing arthropod

*Standard · Wildlife · Burrowing · Original species*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Motivation.** Follow vibrations resembling a nesting site.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.giant-burrowing-arthropod::/stats/attacks/@name=Mandibles/name}} | {{value:adversary.giant-burrowing-arthropod::/stats/attacks/@name=Mandibles/roll}} | {{value:adversary.giant-burrowing-arthropod::/stats/attacks/@name=Mandibles/on_hit}} | {{value:adversary.giant-burrowing-arthropod::/stats/attacks/@name=Mandibles/range}} |

#### Passive abilities

**{{value:adversary.giant-burrowing-arthropod::/stats/abilities/@heading=Burrow%20%C2%B7%20Passive./heading}}** {{value:adversary.giant-burrowing-arthropod::/stats/abilities/@heading=Burrow%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.giant-burrowing-arthropod::/stats/abilities/@heading=Clamp%20%C2%B7%20Action./heading}}** {{value:adversary.giant-burrowing-arthropod::/stats/abilities/@heading=Clamp%20%C2%B7%20Action./text}}

#### GM guidance

An original species for a survey mission. A colony has settled under a field hospital because its pumps imitate the vibration of a nesting site.
