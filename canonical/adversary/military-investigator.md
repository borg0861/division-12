---
id: adversary.military-investigator
type: adversary
title: Military investigator
summary: "A Cardassian investigator who verifies physical evidence, seals, and independent witness statements."
source: Personal Bestiary / Cardassian personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Cardassian
  - Cardassian Union
  - Military
  - Investigation
  defense: 9
  health: 5
  major: 16
  severe: 22
  competence: 2
  save: d6
  attacks:
  - name: Cardassian phase-disruptor pistol
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +8 Wound
    range: 2 zones
    damage_bonus: 8
    damage_type: Wound
    equipment_ref: weapon.cardassian-phase-disruptor-pistol
  - name: Social pressure
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Evidence handling · Passive.
    text: Gain +2 Competence to examine a seal, identify substituted packaging or
      reconstruct the movement of physical evidence.
    section: Passive abilities
    activation: passive
  - heading: Separate the accounts · 1 Threat.
    text: When two willing witnesses are available, arrange to take their statements
      independently before they can confer further. Each retains what they already
      know. The PCs can seek consent to attend or offer their own record.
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
  equipment_text: Cardassian phase-disruptor pistol (Energy).
  equipment_refs:
  - weapon.cardassian-phase-disruptor-pistol
---

# Military investigator

*Standard · Cardassian · Cardassian Union · Military · Investigation*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Equipment.** Cardassian phase-disruptor pistol (Energy).

**Motivation.** Verify a handoff before accepting custody.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.military-investigator::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/name}} | {{value:adversary.military-investigator::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/roll}} | {{value:adversary.military-investigator::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/on_hit}} | {{value:adversary.military-investigator::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/range}} |
| {{value:adversary.military-investigator::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.military-investigator::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.military-investigator::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.military-investigator::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.military-investigator::/stats/abilities/@heading=Evidence%20handling%20%C2%B7%20Passive./heading}}** {{value:adversary.military-investigator::/stats/abilities/@heading=Evidence%20handling%20%C2%B7%20Passive./text}}

#### Threat abilities

**{{value:adversary.military-investigator::/stats/abilities/@heading=Separate%20the%20accounts%20%C2%B7%201%20Threat./heading}}** {{value:adversary.military-investigator::/stats/abilities/@heading=Separate%20the%20accounts%20%C2%B7%201%20Threat./text}}

#### GM guidance

The investigator trusts the seal but distrusts the courier. A second witness to the handoff may settle the matter.
