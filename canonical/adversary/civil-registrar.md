---
id: adversary.civil-registrar
type: adversary
title: Civil registrar
summary: "A Cardassian administrator who authenticates records, traces amendments, and protects staff from improper attribution."
source: Personal Bestiary / Cardassian personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Cardassian
  - Cardassian Union
  - Civil administration
  defense: 9
  health: 5
  major: 16
  severe: 22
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
  - heading: Registry practice · Passive.
    text: Gain +2 Competence to authenticate civil documents or trace who held authority
      to amend an entry.
    section: Passive abilities
    activation: passive
  - heading: Certified extract · Action.
    text: From an accessible register, produce a witnessed copy of a specific entry
      and its amendment history. It establishes what was recorded. Whether the underlying
      claim was true remains open.
    section: Actions
    activation: action
  category: Standard
  health_basis: fixed
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
---

# Civil registrar

*Standard · Cardassian · Cardassian Union · Civil administration*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Motivation.** Clear a disputed signature without exposing staff.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.civil-registrar::/stats/attacks/@name=Unarmed/name}} | {{value:adversary.civil-registrar::/stats/attacks/@name=Unarmed/roll}} | {{value:adversary.civil-registrar::/stats/attacks/@name=Unarmed/on_hit}} | {{value:adversary.civil-registrar::/stats/attacks/@name=Unarmed/range}} |
| {{value:adversary.civil-registrar::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.civil-registrar::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.civil-registrar::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.civil-registrar::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.civil-registrar::/stats/abilities/@heading=Registry%20practice%20%C2%B7%20Passive./heading}}** {{value:adversary.civil-registrar::/stats/abilities/@heading=Registry%20practice%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.civil-registrar::/stats/abilities/@heading=Certified%20extract%20%C2%B7%20Action./heading}}** {{value:adversary.civil-registrar::/stats/abilities/@heading=Certified%20extract%20%C2%B7%20Action./text}}

#### GM guidance

The registrar’s signature appears on a transfer they never authorized. They want the original record preserved and a way to report the discrepancy without implicating their staff.
