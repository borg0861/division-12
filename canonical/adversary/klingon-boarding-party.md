---
id: adversary.klingon-boarding-party
type: adversary
title: Klingon boarding party
summary: "A Klingon squad that holds narrow approaches and withdraws once its assigned objective is secured."
source: Personal Bestiary / Klingon and Romulan personnel
audience: gm
glossary: false
stats:
  keywords:
  - Minion
  - Klingon
  - Klingon Empire
  - Boarding
  defense: 8
  health: 2
  major: 15
  severe: 21
  competence: 0
  save: d4
  attacks:
  - name: Mek’leth
    roll: d20
    attack_modifier: 0
    on_hit: +10 Wound
    range: Engaged
    damage_bonus: 10
    damage_type: Wound
    equipment_ref: weapon.mekleth
  - name: Social pressure
    roll: d20
    attack_modifier: 0
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Hold the threshold · Passive.
    text: While two warriors physically hold a narrow doorway, anyone trying to pass
      through must first get them to yield, displace them or find a way past. A route
      around the position works normally.
    section: Passive abilities
    activation: passive
  health_basis: per_member
  category: Minion
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  - rule.foundation-14-3-minion-squads-and-squadrons
  equipment_text: Mek’leth.
  equipment_refs:
  - weapon.mekleth
---

# Klingon boarding party

*Minion · Klingon · Klingon Empire · Boarding*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 8 | 2 each | 15 | 21 | +0 | d4 |

**Equipment.** Mek’leth.

**Motivation.** Recover the objective and withdraw.

{{block:adversary.borg-maintenance-detail::b-fcc713b1cdcd59}}

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.klingon-boarding-party::/stats/attacks/@name=Mek%E2%80%99leth/name}} | {{value:adversary.klingon-boarding-party::/stats/attacks/@name=Mek%E2%80%99leth/roll}} | {{value:adversary.klingon-boarding-party::/stats/attacks/@name=Mek%E2%80%99leth/on_hit}} | {{value:adversary.klingon-boarding-party::/stats/attacks/@name=Mek%E2%80%99leth/range}} |
| {{value:adversary.klingon-boarding-party::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.klingon-boarding-party::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.klingon-boarding-party::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.klingon-boarding-party::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.klingon-boarding-party::/stats/abilities/@heading=Hold%20the%20threshold%20%C2%B7%20Passive./heading}}** {{value:adversary.klingon-boarding-party::/stats/abilities/@heading=Hold%20the%20threshold%20%C2%B7%20Passive./text}}

#### GM guidance

Four warriors begin with 8 pooled Health. A Severe injury leaves 5 Health and three warriors who can attack three different targets. Their orders might specify a prisoner, a ship’s log or a body. Once they have it, they withdraw.
