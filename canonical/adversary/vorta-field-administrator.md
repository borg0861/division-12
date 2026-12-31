---
id: adversary.vorta-field-administrator
type: adversary
title: Vorta field administrator
summary: "A Dominion logistics specialist who tracks requisitions and redirects available supplies to maintain critical services."
source: Personal Bestiary / Dominion personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Vorta
  - Dominion
  - Logistics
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
  - heading: Allocation records · Passive.
    text: Gain +2 Competence to trace a requisition, identify a supply shortage or
      establish who authorized a diversion.
    section: Passive abilities
    activation: passive
  - heading: Emergency allocation · Action.
    text: Redirect one available supply to a reachable recipient. State who loses
      access and when the new delivery can arrive. A cargo manifest can establish
      the order before the shipment moves.
    section: Actions
    activation: action
  category: Standard
  health_basis: fixed
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
---

# Vorta field administrator

*Standard · Vorta · Dominion · Logistics*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Motivation.** Keep a critical supply route operating.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.vorta-field-administrator::/stats/attacks/@name=Unarmed/name}} | {{value:adversary.vorta-field-administrator::/stats/attacks/@name=Unarmed/roll}} | {{value:adversary.vorta-field-administrator::/stats/attacks/@name=Unarmed/on_hit}} | {{value:adversary.vorta-field-administrator::/stats/attacks/@name=Unarmed/range}} |
| {{value:adversary.vorta-field-administrator::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.vorta-field-administrator::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.vorta-field-administrator::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.vorta-field-administrator::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.vorta-field-administrator::/stats/abilities/@heading=Allocation%20records%20%C2%B7%20Passive./heading}}** {{value:adversary.vorta-field-administrator::/stats/abilities/@heading=Allocation%20records%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.vorta-field-administrator::/stats/abilities/@heading=Emergency%20allocation%20%C2%B7%20Action./heading}}** {{value:adversary.vorta-field-administrator::/stats/abilities/@heading=Emergency%20allocation%20%C2%B7%20Action./text}}

#### GM guidance

Show the crew two requisitions for the same replacement part. A compatible substitute gives the administrator a reason to release it.
