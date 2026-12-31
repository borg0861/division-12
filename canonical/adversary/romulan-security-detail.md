---
id: adversary.romulan-security-detail
type: adversary
title: Romulan security detail
summary: "A paired Romulan guard detail that checks identity and destination at a restricted entrance."
source: Personal Bestiary / Klingon and Romulan personnel
audience: gm
glossary: false
stats:
  keywords:
  - Minion
  - Romulan
  - Romulan Star Empire
  - Security
  defense: 8
  health: 1
  major: 15
  severe: 21
  competence: 0
  save: d4
  attacks:
  - name: Disruptor rifle
    roll: d20
    attack_modifier: 0
    on_hit: +12 Wound
    range: 3 zones
    damage_bonus: 12
    damage_type: Wound
    equipment_ref: weapon.disruptor-rifle
  - name: Social pressure
    roll: d20
    attack_modifier: 0
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Paired credentials · Passive.
    text: At a staffed secure entrance one guard checks identity while another verifies
      the destination. A genuine identity answers the first question. A valid work
      order can answer the second. Resolve a single deception covering both in one
      test.
    section: Passive abilities
    activation: passive
  health_basis: per_member
  category: Minion
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  - rule.foundation-14-3-minion-squads-and-squadrons
  equipment_text: Disruptor rifle (Energy, Two-handed).
  equipment_refs:
  - weapon.disruptor-rifle
---

# Romulan security detail

*Minion · Romulan · Romulan Star Empire · Security*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 8 | 1 each | 15 | 21 | +0 | d4 |

**Equipment.** Disruptor rifle (Energy, Two-handed).

**Motivation.** Confirm identity and destination at a restricted entrance.

{{block:adversary.borg-maintenance-detail::b-fcc713b1cdcd59}}

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.romulan-security-detail::/stats/attacks/@name=Disruptor%20rifle/name}} | {{value:adversary.romulan-security-detail::/stats/attacks/@name=Disruptor%20rifle/roll}} | {{value:adversary.romulan-security-detail::/stats/attacks/@name=Disruptor%20rifle/on_hit}} | {{value:adversary.romulan-security-detail::/stats/attacks/@name=Disruptor%20rifle/range}} |
| {{value:adversary.romulan-security-detail::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.romulan-security-detail::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.romulan-security-detail::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.romulan-security-detail::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.romulan-security-detail::/stats/abilities/@heading=Paired%20credentials%20%C2%B7%20Passive./heading}}** {{value:adversary.romulan-security-detail::/stats/abilities/@heading=Paired%20credentials%20%C2%B7%20Passive./text}}

#### GM guidance

A missing guard changes what the patrol can verify. A surviving detail still uses one shared attack roll with distinct targets.
