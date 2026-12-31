---
id: adversary.security-officer
type: adversary
title: Security officer
summary: "A Starfleet officer who protects bystanders and seeks to apprehend a suspect safely."
source: Personal Bestiary / Starfleet personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Starfleet
  - Security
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
    on_hit: +10 Stress or Wound
    range: 2 zones
    damage_bonus: 10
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
  - heading: Clear the line · Action.
    text: Direct willing bystanders to an accessible safe position. If the route is
      immediately threatened, resolve the danger first. Reassess cover from the new
      positions.
    section: Actions
    activation: action
  - heading: Close the bulkhead · 1 Threat.
    text: After someone crosses an accessible powered doorway, close it behind them.
      Anyone who already crossed stays across. Local controls, an override or another
      route can restore access.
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

# Security officer

*Standard · Starfleet · Security*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Equipment.** Type-2 phaser (Energy, Versatile) when issued.

**Motivation.** Arrest the suspect without exposing bystanders.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.security-officer::/stats/attacks/@name=Type-2%20phaser/name}} | {{value:adversary.security-officer::/stats/attacks/@name=Type-2%20phaser/roll}} | {{value:adversary.security-officer::/stats/attacks/@name=Type-2%20phaser/on_hit}} | {{value:adversary.security-officer::/stats/attacks/@name=Type-2%20phaser/range}} |
| {{value:adversary.security-officer::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.security-officer::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.security-officer::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.security-officer::/stats/attacks/@name=Social%20pressure/range}} |

#### Actions

**{{value:adversary.security-officer::/stats/abilities/@heading=Clear%20the%20line%20%C2%B7%20Action./heading}}** {{value:adversary.security-officer::/stats/abilities/@heading=Clear%20the%20line%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.security-officer::/stats/abilities/@heading=Close%20the%20bulkhead%20%C2%B7%201%20Threat./heading}}** {{value:adversary.security-officer::/stats/abilities/@heading=Close%20the%20bulkhead%20%C2%B7%201%20Threat./text}}

#### GM guidance

A suspect has entered a crowded compartment. The officer wants a safe arrest and will accept a credible plan that gets bystanders clear.
