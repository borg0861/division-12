---
id: adversary.klingon-expedition-leader
type: adversary
title: Klingon expedition leader
summary: "A Klingon search commander who reorganizes rescue efforts and prioritizes the recovery of missing crew."
source: Personal Bestiary / Klingon and Romulan personnel
audience: gm
glossary: false
stats:
  keywords:
  - Solo
  - Klingon
  - Klingon Empire
  - Command
  - Rescue
  defense: 11
  health: 5
  major: 20
  severe: 25
  competence: 6
  save: d10
  attacks:
  - name: D’k tahg
    roll: d20 + 6
    attack_modifier: 6
    on_hit: +10 Wound
    range: Engaged
    damage_bonus: 10
    damage_type: Wound
    equipment_ref: weapon.dk-tahg
  - name: Social pressure
    roll: d20 + 6
    attack_modifier: 6
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Search commander · Passive.
    text: Gain +2 Competence to reconstruct a search pattern or interpret a distress
      report.
    section: Passive abilities
    activation: passive
  - heading: Change the search · Action.
    text: Reassign an attached team to one plausible route. Its old position loses
      any benefit that required the team’s presence. It gains no independent turn.
    section: Actions
    activation: action
  - heading: Open challenge · 1 Threat.
    text: When someone contests the decision to continue, invite a present crew member
      affected by the decision to speak. Let the PCs respond. The crew member can
      advocate either course.
    section: Threat abilities
    activation: threat
    threat_cost: 1
  - heading: Commit the reserve · 2 Threat.
    text: When a rescue route closes, deploy an available reserve team to another
      established approach. Identify what the team leaves unguarded. Use standing
      orders or an appropriate clock for its work.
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
  equipment_text: D’k tahg (Concealable).
  equipment_refs:
  - weapon.dk-tahg
---

# Klingon expedition leader

*Solo · Klingon · Klingon Empire · Command · Rescue*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 11 | 5 per PC | 20 | 25 | +6 | d10 |

**Equipment.** D’k tahg (Concealable).

**Motivation.** Recover the missing scout before leaving.

{{block:adversary.border-commander::b-09646c19cb1468}}

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.klingon-expedition-leader::/stats/attacks/@name=D%E2%80%99k%20tahg/name}} | {{value:adversary.klingon-expedition-leader::/stats/attacks/@name=D%E2%80%99k%20tahg/roll}} | {{value:adversary.klingon-expedition-leader::/stats/attacks/@name=D%E2%80%99k%20tahg/on_hit}} | {{value:adversary.klingon-expedition-leader::/stats/attacks/@name=D%E2%80%99k%20tahg/range}} |
| {{value:adversary.klingon-expedition-leader::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.klingon-expedition-leader::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.klingon-expedition-leader::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.klingon-expedition-leader::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.klingon-expedition-leader::/stats/abilities/@heading=Search%20commander%20%C2%B7%20Passive./heading}}** {{value:adversary.klingon-expedition-leader::/stats/abilities/@heading=Search%20commander%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.klingon-expedition-leader::/stats/abilities/@heading=Change%20the%20search%20%C2%B7%20Action./heading}}** {{value:adversary.klingon-expedition-leader::/stats/abilities/@heading=Change%20the%20search%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.klingon-expedition-leader::/stats/abilities/@heading=Open%20challenge%20%C2%B7%201%20Threat./heading}}** {{value:adversary.klingon-expedition-leader::/stats/abilities/@heading=Open%20challenge%20%C2%B7%201%20Threat./text}}

**{{value:adversary.klingon-expedition-leader::/stats/abilities/@heading=Commit%20the%20reserve%20%C2%B7%202%20Threat./heading}}** {{value:adversary.klingon-expedition-leader::/stats/abilities/@heading=Commit%20the%20reserve%20%C2%B7%202%20Threat./text}}

#### GM guidance

The leader will risk the ship for a missing scout. Give the players the last message from the scout before asking them to argue for retreat.
