---
id: adversary.freight-broker
type: adversary
title: Freight broker
summary: "A criminal logistics specialist who obscures a shipment’s destination and can reroute uncollected cargo."
source: Personal Bestiary / Civilian and covert personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Criminal network
  - Logistics
  defense: 9
  health: 5
  major: 16
  severe: 22
  competence: 2
  save: d6
  attacks:
  - name: Holdout pistol
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +4 Wound
    range: 1 zone
    damage_bonus: 4
    damage_type: Wound
    equipment_ref: weapon.holdout-pistol
  - name: Social pressure
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Split consignment · Passive.
    text: Gain +2 Competence to arrange or trace freight transfers through multiple
      carriers.
    section: Passive abilities
    activation: passive
  - heading: Change of berth · 1 Threat.
    text: When a loading berth comes under observation, redirect an uncollected shipment
      to another available berth. The dispatcher records the change. Cargo already
      seized or loaded stays where it is.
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
  equipment_text: Holdout pistol (Projectile, Concealable), cargo tags and a dispatch
    terminal.
  equipment_refs:
  - weapon.holdout-pistol
---

# Freight broker

*Standard · Criminal network · Logistics*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Equipment.** Holdout pistol (Projectile, Concealable), cargo tags and a dispatch terminal.

**Motivation.** Deliver the consignment without revealing the receiving address.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.freight-broker::/stats/attacks/@name=Holdout%20pistol/name}} | {{value:adversary.freight-broker::/stats/attacks/@name=Holdout%20pistol/roll}} | {{value:adversary.freight-broker::/stats/attacks/@name=Holdout%20pistol/on_hit}} | {{value:adversary.freight-broker::/stats/attacks/@name=Holdout%20pistol/range}} |
| {{value:adversary.freight-broker::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.freight-broker::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.freight-broker::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.freight-broker::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.freight-broker::/stats/abilities/@heading=Split%20consignment%20%C2%B7%20Passive./heading}}** {{value:adversary.freight-broker::/stats/abilities/@heading=Split%20consignment%20%C2%B7%20Passive./text}}

#### Threat abilities

**{{value:adversary.freight-broker::/stats/abilities/@heading=Change%20of%20berth%20%C2%B7%201%20Threat./heading}}** {{value:adversary.freight-broker::/stats/abilities/@heading=Change%20of%20berth%20%C2%B7%201%20Threat./text}}

#### GM guidance

Put the revised berth on a public work order under an innocuous cargo description. The PCs can identify it by matching mass, lifting equipment or the courier’s shift.
