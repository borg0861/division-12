---
id: adversary.collection-custodian
type: adversary
title: Collection custodian
summary: "A cultural heritage specialist who traces ownership and arranges witnessed examinations while protecting an object’s provenance."
source: Personal Bestiary / Civilian and covert personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Civilian
  - Cultural heritage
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
  - heading: Provenance · Passive.
    text: Gain +2 Competence to trace ownership or identify a substitution from physical
      records.
    section: Passive abilities
    activation: passive
  - heading: Witnessed examination · Action.
    text: Arrange a supervised examination of an accessible item. Specify which surfaces
      or records can be inspected safely. The observer chooses what to examine. Opening
      a seal has its ordinary consequences.
    section: Actions
    activation: action
  category: Standard
  health_basis: fixed
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  equipment_text: Accession register, seal reader and storage keys.
---

# Collection custodian

*Standard · Civilian · Cultural heritage*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Equipment.** Accession register, seal reader and storage keys.

**Motivation.** Return each object to the people entitled to decide its future.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.collection-custodian::/stats/attacks/@name=Unarmed/name}} | {{value:adversary.collection-custodian::/stats/attacks/@name=Unarmed/roll}} | {{value:adversary.collection-custodian::/stats/attacks/@name=Unarmed/on_hit}} | {{value:adversary.collection-custodian::/stats/attacks/@name=Unarmed/range}} |
| {{value:adversary.collection-custodian::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.collection-custodian::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.collection-custodian::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.collection-custodian::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.collection-custodian::/stats/abilities/@heading=Provenance%20%C2%B7%20Passive./heading}}** {{value:adversary.collection-custodian::/stats/abilities/@heading=Provenance%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.collection-custodian::/stats/abilities/@heading=Witnessed%20examination%20%C2%B7%20Action./heading}}** {{value:adversary.collection-custodian::/stats/abilities/@heading=Witnessed%20examination%20%C2%B7%20Action./text}}

#### GM guidance

Give the custodian one document that supports the PCs and one that contradicts them. A signed loan agreement might permit examination while reserving removal to the original community.
