---
id: adversary.ferengi-arms-dealer
type: adversary
title: Ferengi arms dealer
summary: "An expert negotiator and appraiser who protects a profitable relationship and may reveal resources held in reserve."
source: Personal Bestiary / Civilian and covert personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Ferengi
  - Independent trade
  defense: 9
  health: 4
  major: 14
  severe: 20
  competence: 2
  save: d6
  attacks:
  - name: Unarmed
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +0 Stress
    range: Engaged
    damage_bonus: 0
    damage_type: Stress
    equipment_ref: weapon.unarmed
  - name: Social pressure
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Expert Negotiator · Passive.
    text: Gain +4 Competence to negotiate, appraise merchandise or misrepresent value.
      When a PC rolls to expose a deception, consider the dealer’s expertise when
      setting Difficulty. The bonus does not apply to attacks.
    section: Passive abilities
    activation: passive
  - heading: Hidden Assets · 1 Threat.
    text: When the crew blocks a plan, reveal a plausible contact, resource or piece
      of equipment the dealer held in reserve. Preserve the outcome of the PCs’
      action.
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
  equipment_text: Appraisal kit and a private sales ledger.
---

# Ferengi arms dealer

*Standard · Ferengi · Independent trade*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 4 | 14 | 20 | +2 | d6 |

**Equipment.** Appraisal kit and a private sales ledger.

**Motivation.** Preserve a profitable relationship without absorbing the cost of a failed sale.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.ferengi-arms-dealer::/stats/attacks/@name=Unarmed/name}} | {{value:adversary.ferengi-arms-dealer::/stats/attacks/@name=Unarmed/roll}} | {{value:adversary.ferengi-arms-dealer::/stats/attacks/@name=Unarmed/on_hit}} | {{value:adversary.ferengi-arms-dealer::/stats/attacks/@name=Unarmed/range}} |
| {{value:adversary.ferengi-arms-dealer::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.ferengi-arms-dealer::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.ferengi-arms-dealer::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.ferengi-arms-dealer::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.ferengi-arms-dealer::/stats/abilities/@heading=Expert%20Negotiator%20%C2%B7%20Passive./heading}}** {{value:adversary.ferengi-arms-dealer::/stats/abilities/@heading=Expert%20Negotiator%20%C2%B7%20Passive./text}}

#### Threat abilities

**{{value:adversary.ferengi-arms-dealer::/stats/abilities/@heading=Hidden%20Assets%20%C2%B7%201%20Threat./heading}}** {{value:adversary.ferengi-arms-dealer::/stats/abilities/@heading=Hidden%20Assets%20%C2%B7%201%20Threat./text}}

#### GM guidance

The listed Health and thresholds already reflect the lower values in §14.5. Decide whether the sale is lawful. A dealer with a valid export permit might insist that the PCs explain why a supposedly harmless component is suddenly classified.
