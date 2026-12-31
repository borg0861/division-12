---
id: adversary.officer-in-command
type: adversary
title: Officer in command
summary: "A Starfleet commander handling competing mandates, evacuations, and personnel assignments without abandoning those in danger."
source: Personal Bestiary / Starfleet personnel
audience: gm
glossary: false
stats:
  keywords:
  - Solo
  - Starfleet
  - Command
  defense: 11
  health: 5
  major: 20
  severe: 25
  competence: 6
  save: d10
  attacks:
  - name: Type-2 phaser
    roll: d20 + 6
    attack_modifier: 6
    on_hit: +8 Stress or Wound
    range: 2 zones
    damage_bonus: 8
    damage_type: Stress or Wound
    equipment_ref: weapon.type-2-phaser
  - name: Social pressure
    roll: d20 + 6
    attack_modifier: 6
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Operational judgment · Passive.
    text: Gain +2 Competence to evaluate evacuation plans and coordinate shipboard
      logistics.
    section: Passive abilities
    activation: passive
  - heading: Redirect personnel · Action.
    text: Reassign an available detail to one feasible task under standing orders.
      Its former assignment loses any benefit that depends on the detail’s presence.
      This grants no extra attack or activation.
    section: Actions
    activation: action
  - heading: Request a ruling · 1 Threat.
    text: When two lawful mandates appear to conflict, bring a reachable superior
      into the conversation. The superior may support the PCs. Once the dispute
      is resolved, the same objection cannot reopen it.
    section: Threat abilities
    activation: threat
    threat_cost: 1
  - heading: Emergency diversion · 2 Threat.
    text: When an established hazard threatens lives, divert one available transport
      resource to rescue those endangered. Tell the players whom it will save and
      what other trip must wait. Another solution can release the resource. This cannot
      undo a completed rescue.
    section: Threat abilities
    activation: threat
    threat_cost: 2
  health_basis: per_hero
  category: Solo
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  - rule.foundation-14-4-solos
  - rule.threat
  equipment_text: Type-2 phaser (Energy, Versatile) when issued.
  equipment_refs:
  - weapon.type-2-phaser
---

# Officer in command

*Solo · Starfleet · Command*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 11 | 5 per PC | 20 | 25 | +6 | d10 |

**Equipment.** Type-2 phaser (Energy, Versatile) when issued.

**Motivation.** Complete the evacuation without abandoning a missing passenger.

{{block:adversary.border-commander::b-09646c19cb1468}}

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.officer-in-command::/stats/attacks/@name=Type-2%20phaser/name}} | {{value:adversary.officer-in-command::/stats/attacks/@name=Type-2%20phaser/roll}} | {{value:adversary.officer-in-command::/stats/attacks/@name=Type-2%20phaser/on_hit}} | {{value:adversary.officer-in-command::/stats/attacks/@name=Type-2%20phaser/range}} |
| {{value:adversary.officer-in-command::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.officer-in-command::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.officer-in-command::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.officer-in-command::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.officer-in-command::/stats/abilities/@heading=Operational%20judgment%20%C2%B7%20Passive./heading}}** {{value:adversary.officer-in-command::/stats/abilities/@heading=Operational%20judgment%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.officer-in-command::/stats/abilities/@heading=Redirect%20personnel%20%C2%B7%20Action./heading}}** {{value:adversary.officer-in-command::/stats/abilities/@heading=Redirect%20personnel%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.officer-in-command::/stats/abilities/@heading=Request%20a%20ruling%20%C2%B7%201%20Threat./heading}}** {{value:adversary.officer-in-command::/stats/abilities/@heading=Request%20a%20ruling%20%C2%B7%201%20Threat./text}}

**{{value:adversary.officer-in-command::/stats/abilities/@heading=Emergency%20diversion%20%C2%B7%202%20Threat./heading}}** {{value:adversary.officer-in-command::/stats/abilities/@heading=Emergency%20diversion%20%C2%B7%202%20Threat./text}}

#### GM guidance

Use the Solo profile when a single officer can contest the crew across several fronts. The acting commander has an evacuation deadline, a missing passenger and orders to depart. A viable recovery plan or a verified lawful directive can end the confrontation immediately.
