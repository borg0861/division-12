---
id: adversary.targ
type: adversary
title: Targ
summary: "A scent-tracking animal that recognizes a handler’s belongings and defends its young."
source: Personal Bestiary / Wildlife
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Wildlife
  - Tracking
  defense: 9
  health: 5
  major: 16
  severe: 22
  competence: 2
  save: d6
  attacks:
  - name: Tusks
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +4 Wound
    range: Engaged
    damage_bonus: 4
    damage_type: Wound
  abilities:
  - heading: Scent trail · Passive.
    text: Gain +2 Competence to follow an available scent or distinguish a familiar
      handler’s belongings. The animal indicates a direction or reacts to an object.
      The PCs interpret the behavior.
    section: Passive abilities
    activation: passive
  - heading: Tusk rush · 1 Threat.
    text: After the targ moves into engagement and hits with its tusks on the same
      turn, knock a target Prone if the size and footing allow. Standing costs a Move.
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

# Targ

*Standard · Wildlife · Tracking*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Motivation.** Find a familiar handler or protect nearby young.

Targs are familiar companions in Klingon culture, and children may keep them as pets. The profile can represent a domestic animal or one defending its young in the wild.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.targ::/stats/attacks/@name=Tusks/name}} | {{value:adversary.targ::/stats/attacks/@name=Tusks/roll}} | {{value:adversary.targ::/stats/attacks/@name=Tusks/on_hit}} | {{value:adversary.targ::/stats/attacks/@name=Tusks/range}} |

#### Passive abilities

**{{value:adversary.targ::/stats/abilities/@heading=Scent%20trail%20%C2%B7%20Passive./heading}}** {{value:adversary.targ::/stats/abilities/@heading=Scent%20trail%20%C2%B7%20Passive./text}}

#### Threat abilities

**{{value:adversary.targ::/stats/abilities/@heading=Tusk%20rush%20%C2%B7%201%20Threat./heading}}** {{value:adversary.targ::/stats/abilities/@heading=Tusk%20rush%20%C2%B7%201%20Threat./text}}

#### GM guidance

A domestic targ keeps trying to force its way into a sealed cargo bay. Its handler is missing. An abandoned uniform inside may explain the behavior, or the handler may still be in there. A wild targ cornered beside its young wants a clear route away from the crew.
