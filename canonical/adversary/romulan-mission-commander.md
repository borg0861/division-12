---
id: adversary.romulan-mission-commander
type: adversary
title: Romulan mission commander
summary: "A Romulan commander who negotiates terms and can offer a private rescue without conceding responsibility publicly."
source: Personal Bestiary / Klingon and Romulan personnel
audience: gm
glossary: false
stats:
  keywords:
  - Solo
  - Romulan
  - Romulan Star Empire
  - Command
  defense: 11
  health: 5
  major: 20
  severe: 25
  competence: 6
  save: d10
  attacks:
  - name: Romulan disruptor
    roll: d20 + 6
    attack_modifier: 6
    on_hit: +10 Wound
    range: 2 zones
    damage_bonus: 10
    damage_type: Wound
    equipment_ref: weapon.romulan-disruptor
  - name: Social pressure
    roll: d20 + 6
    attack_modifier: 6
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Diplomatic practice · Passive.
    text: Gain +2 Competence to interpret the scope of a mandate or verify a delegation
      of authority.
    section: Passive abilities
    activation: passive
  - heading: Set terms · Action.
    text: Open a channel and propose one concrete concession. If pressing an established
      claim in social combat, resolve one social attack instead. Do not resolve both
      procedures for the same statement.
    section: Actions
    activation: action
  - heading: Restricted channel · 1 Threat.
    text: When a participant requests privacy, offer an available secure channel.
      Announce who will lose access before the participants choose whether to switch.
    section: Threat abilities
    activation: threat
    threat_cost: 1
  - heading: Recall the detail · 2 Threat.
    text: When a source is exposed, send a reachable extraction team to an established
      pickup point. Give the PCs its route or a warning from the source. Resolve
      any contested removal normally.
    section: Threat abilities
    activation: threat
    threat_cost: 2
  health_basis: per_hero
  category: Solo
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  - rule.foundation-14-4-solos
  - rule.threat
  equipment_text: Romulan disruptor (Energy).
  equipment_refs:
  - weapon.romulan-disruptor
---

# Romulan mission commander

*Solo · Romulan · Romulan Star Empire · Command*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 11 | 5 per PC | 20 | 25 | +6 | d10 |

**Equipment.** Romulan disruptor (Energy).

**Motivation.** Authorize a rescue without admitting a border violation.

{{block:adversary.border-commander::b-09646c19cb1468}}

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.romulan-mission-commander::/stats/attacks/@name=Romulan%20disruptor/name}} | {{value:adversary.romulan-mission-commander::/stats/attacks/@name=Romulan%20disruptor/roll}} | {{value:adversary.romulan-mission-commander::/stats/attacks/@name=Romulan%20disruptor/on_hit}} | {{value:adversary.romulan-mission-commander::/stats/attacks/@name=Romulan%20disruptor/range}} |
| {{value:adversary.romulan-mission-commander::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.romulan-mission-commander::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.romulan-mission-commander::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.romulan-mission-commander::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.romulan-mission-commander::/stats/abilities/@heading=Diplomatic%20practice%20%C2%B7%20Passive./heading}}** {{value:adversary.romulan-mission-commander::/stats/abilities/@heading=Diplomatic%20practice%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.romulan-mission-commander::/stats/abilities/@heading=Set%20terms%20%C2%B7%20Action./heading}}** {{value:adversary.romulan-mission-commander::/stats/abilities/@heading=Set%20terms%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.romulan-mission-commander::/stats/abilities/@heading=Restricted%20channel%20%C2%B7%201%20Threat./heading}}** {{value:adversary.romulan-mission-commander::/stats/abilities/@heading=Restricted%20channel%20%C2%B7%201%20Threat./text}}

**{{value:adversary.romulan-mission-commander::/stats/abilities/@heading=Recall%20the%20detail%20%C2%B7%202%20Threat./heading}}** {{value:adversary.romulan-mission-commander::/stats/abilities/@heading=Recall%20the%20detail%20%C2%B7%202%20Threat./text}}

#### GM guidance

The commander can authorize a rescue privately but fears a public admission that the expedition crossed a border. Give the PCs a way to distinguish saving the crew from assigning responsibility.
