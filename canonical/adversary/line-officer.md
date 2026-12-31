---
id: adversary.line-officer
type: adversary
title: Line officer
summary: "A Starfleet officer who verifies orders, duty assignments, and authority for transfers."
source: Personal Bestiary / Starfleet personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Starfleet
  - Watch duty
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
  - heading: Duty log · Passive.
    text: Gain +2 Competence to authenticate orders, reconstruct duty assignments
      or trace a chain of custody.
    section: Passive abilities
    activation: passive
  - heading: Call the recipient · 1 Threat.
    text: When a transfer is requested, open a channel to a reachable receiving officer
      who can identify a discrepancy or offer an alternative. An authorized transfer
      already completed stands.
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
  equipment_text: Type-2 phaser (Energy, Versatile) when issued.
  equipment_refs:
  - weapon.type-2-phaser
---

# Line officer

*Standard · Starfleet · Watch duty*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Equipment.** Type-2 phaser (Energy, Versatile) when issued.

**Motivation.** Verify who will take responsibility for a transfer.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.line-officer::/stats/attacks/@name=Type-2%20phaser/name}} | {{value:adversary.line-officer::/stats/attacks/@name=Type-2%20phaser/roll}} | {{value:adversary.line-officer::/stats/attacks/@name=Type-2%20phaser/on_hit}} | {{value:adversary.line-officer::/stats/attacks/@name=Type-2%20phaser/range}} |
| {{value:adversary.line-officer::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.line-officer::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.line-officer::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.line-officer::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.line-officer::/stats/abilities/@heading=Duty%20log%20%C2%B7%20Passive./heading}}** {{value:adversary.line-officer::/stats/abilities/@heading=Duty%20log%20%C2%B7%20Passive./text}}

#### Threat abilities

**{{value:adversary.line-officer::/stats/abilities/@heading=Call%20the%20recipient%20%C2%B7%201%20Threat./heading}}** {{value:adversary.line-officer::/stats/abilities/@heading=Call%20the%20recipient%20%C2%B7%201%20Threat./text}}

#### GM guidance

A watch officer can release a shuttle but needs to know who accepts responsibility for its passengers. A recorded handoff or a verified emergency order resolves the problem.
