---
id: adversary.house-champion
type: adversary
title: House champion
summary: "A Klingon duelist seeking a public resolution to an allegation through evidence, judgment, or combat."
source: Personal Bestiary / Klingon and Romulan personnel
audience: gm
glossary: false
stats:
  keywords:
  - Elite
  - Klingon
  - Klingon Empire
  - House service
  - Duelist
  defense: 10
  health: 9
  major: 18
  severe: 24
  competence: 4
  save: d8
  attacks:
  - name: Bat’leth
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +12 Wound
    range: Engaged
    damage_bonus: 12
    damage_type: Wound
    equipment_ref: weapon.batleth
  - name: Social pressure
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Shake It Off · Passive.
    text: At the beginning of a turn, even while Incapacitated, lose 2 Health without
      mitigation to clear one Condition the NPC could reasonably overcome. No
      Action, Threat or save is required. Physical obstacles still apply.
    section: Passive abilities
    activation: passive
  - heading: Call for judgment · Action.
    text: State the charge and produce a witness or piece of evidence before an audience
      able to rule on it. Resolve one social attack if the charge advances the stakes.
    section: Actions
    activation: action
  - heading: Break the line · 2 Threat.
    text: After a successful melee hit, the champion may also knock a target Prone
      if physically capable of doing so. The target can stand with a Move.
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
  equipment_text: Bat’leth (Two-handed).
  equipment_refs:
  - weapon.batleth
---

# House champion

*Elite · Klingon · Klingon Empire · House service · Duelist*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 10 | 9 | 18 | 24 | +4 | d8 |

**Equipment.** Bat’leth (Two-handed).

**Motivation.** Settle a public allegation before the same audience.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.house-champion::/stats/attacks/@name=Bat%E2%80%99leth/name}} | {{value:adversary.house-champion::/stats/attacks/@name=Bat%E2%80%99leth/roll}} | {{value:adversary.house-champion::/stats/attacks/@name=Bat%E2%80%99leth/on_hit}} | {{value:adversary.house-champion::/stats/attacks/@name=Bat%E2%80%99leth/range}} |
| {{value:adversary.house-champion::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.house-champion::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.house-champion::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.house-champion::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.house-champion::/stats/abilities/@heading=Shake%20It%20Off%20%C2%B7%20Passive./heading}}** {{value:adversary.house-champion::/stats/abilities/@heading=Shake%20It%20Off%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.house-champion::/stats/abilities/@heading=Call%20for%20judgment%20%C2%B7%20Action./heading}}** {{value:adversary.house-champion::/stats/abilities/@heading=Call%20for%20judgment%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.house-champion::/stats/abilities/@heading=Break%20the%20line%20%C2%B7%202%20Threat./heading}}** {{value:adversary.house-champion::/stats/abilities/@heading=Break%20the%20line%20%C2%B7%202%20Threat./text}}

#### GM guidance

The champion demands a public answer to a specific allegation. A credible correction before the same audience may be worth more than a duel.
