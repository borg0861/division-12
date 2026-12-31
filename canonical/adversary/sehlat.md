---
id: adversary.sehlat
type: adversary
title: Sehlat
summary: "A protective animal that recognizes a familiar companion by scent and may place itself between that companion and danger."
source: Personal Bestiary / Additional wildlife and anomalous encounters
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Wildlife
  - Protective
  defense: 9
  health: 5
  major: 16
  severe: 22
  competence: 2
  save: d6
  attacks:
  - name: Fangs
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +6 Wound
    range: Engaged
    damage_bonus: 6
    damage_type: Wound
  abilities:
  - heading: Familiar charge · Passive.
    text: A bonded sehlat recognizes a familiar person by scent even when a uniform
      or visual disguise changes. It can signal recognition without explaining it.
    section: Passive abilities
    activation: passive
  - heading: Interpose · Action.
    text: Move between a threatened companion and an approaching danger if the route
      is open and movement available. Apply cover only if the animal actually obstructs
      the attack.
    section: Actions
    activation: action
  category: Standard
  health_basis: fixed
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
---

# Sehlat

*Standard · Wildlife · Protective*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Motivation.** Stay with a familiar charge until help arrives.

Vulcan sehlats resemble large, fanged bears. They can form close bonds with people, as Spock did with his childhood companion I-Chaya.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.sehlat::/stats/attacks/@name=Fangs/name}} | {{value:adversary.sehlat::/stats/attacks/@name=Fangs/roll}} | {{value:adversary.sehlat::/stats/attacks/@name=Fangs/on_hit}} | {{value:adversary.sehlat::/stats/attacks/@name=Fangs/range}} |

#### Passive abilities

**{{value:adversary.sehlat::/stats/abilities/@heading=Familiar%20charge%20%C2%B7%20Passive./heading}}** {{value:adversary.sehlat::/stats/abilities/@heading=Familiar%20charge%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.sehlat::/stats/abilities/@heading=Interpose%20%C2%B7%20Action./heading}}** {{value:adversary.sehlat::/stats/abilities/@heading=Interpose%20%C2%B7%20Action./text}}

#### GM guidance

A sehlat refusing to leave an apparently empty cave may be protecting an injured traveler behind a rockfall. Give it a safe way to lead the rescuers inside.
