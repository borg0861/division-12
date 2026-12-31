---
id: adversary.mercenary-escort-leader
type: adversary
title: Mercenary escort leader
summary: "A contracted escort who surveys extraction routes and protects a willing client or assigned cargo."
source: Personal Bestiary / Civilian and covert personnel
audience: gm
glossary: false
stats:
  keywords:
  - Elite
  - Mercenary
  - Protection
  defense: 10
  health: 9
  major: 18
  severe: 24
  competence: 4
  save: d8
  attacks:
  - name: Disruptor rifle
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +12 Wound
    range: 3 zones
    damage_bonus: 12
    damage_type: Wound
    equipment_ref: weapon.disruptor-rifle
  - name: Social pressure
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Route survey · Passive.
    text: Gain +2 Competence to inspect extraction routes for ambushes or bottlenecks.
    section: Passive abilities
    activation: passive
  - heading: Move the client · Action.
    text: Escort a willing client along an open route to cover within the same zone.
      The client must be able to move. A blocked or contested route requires ordinary
      resolution. Reassess cover at the destination.
    section: Actions
    activation: action
  - heading: Abandon the package · 1 Threat.
    text: When pursuit begins, release a bulky load already under the escort’s control
      into a narrow route. It becomes a minor obstacle if it actually obstructs pursuit.
      The pursuers can recover the abandoned cargo.
    section: Threat abilities
    activation: threat
    threat_cost: 1
  category: Elite
  health_basis: fixed
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  - rule.threat
  equipment_text: Disruptor rifle (Energy, Two-handed) and medium armor. Use 22/28
    against protected hits, including the armor bonus.
  equipment_refs:
  - armor.medium-armor
  - weapon.disruptor-rifle
---

# Mercenary escort leader

*Elite · Mercenary · Protection*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 10 | 9 | 18 | 24 | +4 | d8 |

**Equipment.** Disruptor rifle (Energy, Two-handed) and medium armor. Use 22/28 against protected hits, including the armor bonus.

**Motivation.** Get the named client out alive and leave the employer able to pay.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.mercenary-escort-leader::/stats/attacks/@name=Disruptor%20rifle/name}} | {{value:adversary.mercenary-escort-leader::/stats/attacks/@name=Disruptor%20rifle/roll}} | {{value:adversary.mercenary-escort-leader::/stats/attacks/@name=Disruptor%20rifle/on_hit}} | {{value:adversary.mercenary-escort-leader::/stats/attacks/@name=Disruptor%20rifle/range}} |
| {{value:adversary.mercenary-escort-leader::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.mercenary-escort-leader::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.mercenary-escort-leader::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.mercenary-escort-leader::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.mercenary-escort-leader::/stats/abilities/@heading=Route%20survey%20%C2%B7%20Passive./heading}}** {{value:adversary.mercenary-escort-leader::/stats/abilities/@heading=Route%20survey%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.mercenary-escort-leader::/stats/abilities/@heading=Move%20the%20client%20%C2%B7%20Action./heading}}** {{value:adversary.mercenary-escort-leader::/stats/abilities/@heading=Move%20the%20client%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.mercenary-escort-leader::/stats/abilities/@heading=Abandon%20the%20package%20%C2%B7%201%20Threat./heading}}** {{value:adversary.mercenary-escort-leader::/stats/abilities/@heading=Abandon%20the%20package%20%C2%B7%201%20Threat./text}}

#### GM guidance

Write down whether the contract protects a person, object or both. If it protects only the courier, an offer of safe passage may end the shooting immediately.
