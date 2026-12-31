---
id: adversary.romulan-research-officer
type: adversary
title: Romulan research officer
summary: "A Romulan researcher who verifies findings through controlled comparisons without identifying the samples’ origins."
source: Personal Bestiary / Klingon and Romulan personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Romulan
  - Romulan Star Empire
  - Research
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
    on_hit: +8 Wound
    range: 2 zones
    damage_bonus: 8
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
  - heading: Instrument specialist · Passive.
    text: Gain +2 Competence to calibrate instruments or identify an experimental
      error.
    section: Passive abilities
    activation: passive
  - heading: Blind comparison · Action.
    text: Supply two anonymized samples for a controlled comparison. An appropriate
      test can establish which shows the phenomenon. Neither sample’s origin is revealed
      by the labels alone.
    section: Actions
    activation: action
  category: Standard
  health_basis: fixed
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  equipment_text: Romulan disruptor (Energy).
  equipment_refs:
  - weapon.romulan-disruptor
---

# Romulan research officer

*Standard · Romulan · Romulan Star Empire · Research*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Equipment.** Romulan disruptor (Energy).

**Motivation.** Share a finding without exposing the entire project.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.romulan-research-officer::/stats/attacks/@name=Romulan%20disruptor/name}} | {{value:adversary.romulan-research-officer::/stats/attacks/@name=Romulan%20disruptor/roll}} | {{value:adversary.romulan-research-officer::/stats/attacks/@name=Romulan%20disruptor/on_hit}} | {{value:adversary.romulan-research-officer::/stats/attacks/@name=Romulan%20disruptor/range}} |
| {{value:adversary.romulan-research-officer::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.romulan-research-officer::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.romulan-research-officer::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.romulan-research-officer::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.romulan-research-officer::/stats/abilities/@heading=Instrument%20specialist%20%C2%B7%20Passive./heading}}** {{value:adversary.romulan-research-officer::/stats/abilities/@heading=Instrument%20specialist%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.romulan-research-officer::/stats/abilities/@heading=Blind%20comparison%20%C2%B7%20Action./heading}}** {{value:adversary.romulan-research-officer::/stats/abilities/@heading=Blind%20comparison%20%C2%B7%20Action./text}}

#### GM guidance

The officer will share a dangerous finding if the PCs provide a way to verify it without exposing the rest of the project.
