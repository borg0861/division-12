---
id: adversary.romulan-watch-officer
type: adversary
title: Romulan watch officer
summary: "A Romulan watch officer who analyzes sensor contacts and preserves the last confirmed reading when a contact disappears."
source: Personal Bestiary / Klingon and Romulan personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Romulan
  - Romulan Star Empire
  - Watch duty
  defense: 9
  health: 5
  major: 16
  severe: 22
  competence: 2
  save: d6
  attacks:
  - name: Romulan disruptor
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +10 Wound
    range: 2 zones
    damage_bonus: 10
    damage_type: Wound
    equipment_ref: weapon.romulan-disruptor
  - name: Social pressure
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Signal analyst · Passive.
    text: Gain +2 Competence to classify sensor returns or compare traffic logs.
    section: Passive abilities
    activation: passive
  - heading: Preserve the contact · 1 Threat.
    text: When a tracked contact disappears, send the last confirmed reading to a
      reachable station. This preserves the record without reacquiring the contact
      or defeating concealment.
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
  equipment_text: Romulan disruptor (Energy).
  equipment_refs:
  - weapon.romulan-disruptor
---

# Romulan watch officer

*Standard · Romulan · Romulan Star Empire · Watch duty*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Equipment.** Romulan disruptor (Energy).

**Motivation.** Account for an anomalous sensor contact.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.romulan-watch-officer::/stats/attacks/@name=Romulan%20disruptor/name}} | {{value:adversary.romulan-watch-officer::/stats/attacks/@name=Romulan%20disruptor/roll}} | {{value:adversary.romulan-watch-officer::/stats/attacks/@name=Romulan%20disruptor/on_hit}} | {{value:adversary.romulan-watch-officer::/stats/attacks/@name=Romulan%20disruptor/range}} |
| {{value:adversary.romulan-watch-officer::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.romulan-watch-officer::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.romulan-watch-officer::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.romulan-watch-officer::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.romulan-watch-officer::/stats/abilities/@heading=Signal%20analyst%20%C2%B7%20Passive./heading}}** {{value:adversary.romulan-watch-officer::/stats/abilities/@heading=Signal%20analyst%20%C2%B7%20Passive./text}}

#### Threat abilities

**{{value:adversary.romulan-watch-officer::/stats/abilities/@heading=Preserve%20the%20contact%20%C2%B7%201%20Threat./heading}}** {{value:adversary.romulan-watch-officer::/stats/abilities/@heading=Preserve%20the%20contact%20%C2%B7%201%20Threat./text}}

#### GM guidance

The officer needs a reason to disregard a sensor contact before signing the watch report. A reproducible false return is persuasive.
