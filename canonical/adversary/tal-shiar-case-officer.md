---
id: adversary.tal-shiar-case-officer
type: adversary
title: Tal Shiar case officer
summary: "A Romulan intelligence officer who protects an informant and offers verifiable substitutes for identifying information."
source: Personal Bestiary / Klingon and Romulan personnel
audience: gm
glossary: false
stats:
  keywords:
  - Elite
  - Romulan
  - Romulan Star Empire
  - Tal Shiar
  - Intelligence
  defense: 10
  health: 9
  major: 18
  severe: 24
  competence: 4
  save: d8
  attacks:
  - name: Romulan disruptor
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +10 Wound
    range: 2 zones
    damage_bonus: 10
    damage_type: Wound
    equipment_ref: weapon.romulan-disruptor
  - name: Social pressure
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Source protection · Passive.
    text: Gain +2 Competence to identify which details in a record could expose an
      informant.
    section: Passive abilities
    activation: passive
  - heading: Offer a substitute · Action.
    text: Offer verifiable evidence in exchange for withdrawing a demand for the source’s
      identity. Use negotiation when the terms are disputed. The offer alone cannot
      compel agreement.
    section: Actions
    activation: action
  - heading: Cutout · 2 Threat.
    text: When a courier is identified, reveal a plausible intermediary connecting
      them to the next handoff. The courier remains identified and any recovered evidence
      remains valid. Give the PCs a lead to the intermediary.
    section: Threat abilities
    activation: threat
    threat_cost: 2
  category: Elite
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

# Tal Shiar case officer

*Elite · Romulan · Romulan Star Empire · Tal Shiar · Intelligence*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 10 | 9 | 18 | 24 | +4 | d8 |

**Equipment.** Romulan disruptor (Energy).

**Motivation.** Protect the informant while completing the handoff.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.tal-shiar-case-officer::/stats/attacks/@name=Romulan%20disruptor/name}} | {{value:adversary.tal-shiar-case-officer::/stats/attacks/@name=Romulan%20disruptor/roll}} | {{value:adversary.tal-shiar-case-officer::/stats/attacks/@name=Romulan%20disruptor/on_hit}} | {{value:adversary.tal-shiar-case-officer::/stats/attacks/@name=Romulan%20disruptor/range}} |
| {{value:adversary.tal-shiar-case-officer::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.tal-shiar-case-officer::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.tal-shiar-case-officer::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.tal-shiar-case-officer::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.tal-shiar-case-officer::/stats/abilities/@heading=Source%20protection%20%C2%B7%20Passive./heading}}** {{value:adversary.tal-shiar-case-officer::/stats/abilities/@heading=Source%20protection%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.tal-shiar-case-officer::/stats/abilities/@heading=Offer%20a%20substitute%20%C2%B7%20Action./heading}}** {{value:adversary.tal-shiar-case-officer::/stats/abilities/@heading=Offer%20a%20substitute%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.tal-shiar-case-officer::/stats/abilities/@heading=Cutout%20%C2%B7%202%20Threat./heading}}** {{value:adversary.tal-shiar-case-officer::/stats/abilities/@heading=Cutout%20%C2%B7%202%20Threat./text}}

#### GM guidance

Decide whom the officer is protecting and what that source has already disclosed. A promise to keep a name out of a report can be tested against the PCs’ actual authority.
