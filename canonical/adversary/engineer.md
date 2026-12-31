---
id: adversary.engineer
type: adversary
title: Engineer
summary: "A Starfleet engineer who diagnoses system dependencies and isolates failing circuits while protecting critical services."
source: Personal Bestiary / Starfleet personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Starfleet
  - Engineering
  defense: 9
  health: 5
  major: 16
  severe: 22
  competence: 2
  save: d6
  attacks:
  - name: Type-2 phaser
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +8 Stress or Wound
    range: 2 zones
    damage_bonus: 8
    damage_type: Stress or Wound
    equipment_ref: weapon.type-2-phaser
  - name: Social pressure
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Trace the feed · Passive.
    text: Gain +2 Competence to diagnose faults or identify dependencies between installed
      systems.
    section: Passive abilities
    activation: passive
  - heading: Isolate the branch · Action.
    text: Disconnect one accessible circuit. Identify what loses power and what remains
      live. Use an engineering test if the isolation is uncertain. Restoring power
      elsewhere may leave this circuit disconnected.
    section: Actions
    activation: action
  category: Standard
  health_basis: fixed
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  equipment_text: Type-2 phaser (Energy, Versatile) when issued, toolkit.
  equipment_refs:
  - technology.technology-engineering-toolkit
  - weapon.type-2-phaser
---

# Engineer

*Standard · Starfleet · Engineering*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Equipment.** Type-2 phaser (Energy, Versatile) when issued, toolkit.

**Motivation.** Keep critical services running during a repair.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.engineer::/stats/attacks/@name=Type-2%20phaser/name}} | {{value:adversary.engineer::/stats/attacks/@name=Type-2%20phaser/roll}} | {{value:adversary.engineer::/stats/attacks/@name=Type-2%20phaser/on_hit}} | {{value:adversary.engineer::/stats/attacks/@name=Type-2%20phaser/range}} |
| {{value:adversary.engineer::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.engineer::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.engineer::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.engineer::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.engineer::/stats/abilities/@heading=Trace%20the%20feed%20%C2%B7%20Passive./heading}}** {{value:adversary.engineer::/stats/abilities/@heading=Trace%20the%20feed%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.engineer::/stats/abilities/@heading=Isolate%20the%20branch%20%C2%B7%20Action./heading}}** {{value:adversary.engineer::/stats/abilities/@heading=Isolate%20the%20branch%20%C2%B7%20Action./text}}

#### GM guidance

The engineer refuses to cut power to a containment rig because the same feed runs a medical isolation ward. An independent supply for the ward changes the answer.
