---
id: adversary.jemhadar-first
type: adversary
title: Jem’Hadar First
summary: "A Jem’Hadar commander who identifies concealed approaches, redeploys attached teams, and protects an assigned objective."
source: Personal Bestiary / Dominion personnel
audience: gm
glossary: false
stats:
  keywords:
  - Elite
  - Jem’Hadar
  - Dominion
  - Command
  defense: 10
  health: 9
  major: 18
  severe: 24
  competence: 4
  save: d8
  attacks:
  - name: Jem’Hadar plasma rifle
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +12 Wound
    range: 3 zones
    damage_bonus: 12
    damage_type: Wound
    equipment_ref: weapon.jemhadar-plasma-rifle
  - name: Social pressure
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Shrouding.
    text: When a Jem’Hadar can shroud, conventional sight alone cannot locate the
      concealed individual. Give the crew a chance to notice disturbed dust, displaced
      water or another tell. Resolve detection only when uncertain. Use ordinary blind
      fire where appropriate. Determine surprise once for the encounter. Shrouding
      never grants another turn.
    section: Passive abilities
    activation: passive
  - heading: Read the ambush · Passive.
    text: Gain +2 Competence to identify concealed approaches and likely fields of
      fire.
    section: Passive abilities
    activation: passive
  - heading: Redeploy · Action.
    text: Send an attached team to secure a new position. The old position loses protection
      the team supplied. Movement takes a plausible route and grants no free attack.
      An independent squad moves on its own activation.
    section: Actions
    activation: action
  - heading: Preserve the objective · 1 Threat.
    text: When an item is about to be left unattended, direct a present, willing subordinate
      to take custody of it. They must already be within reach. Contested possession
      requires ordinary resolution.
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
  equipment_text: Jem’Hadar plasma rifle (Energy, Two-handed), medium armor when issued
    (22/28 against protected hits, already adjusted).
  equipment_refs:
  - armor.medium-armor
  - weapon.jemhadar-plasma-rifle
---

# Jem’Hadar First

*Elite · Jem’Hadar · Dominion · Command*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 10 | 9 | 18 | 24 | +4 | d8 |

**Equipment.** Jem’Hadar plasma rifle (Energy, Two-handed), medium armor when issued (22/28 against protected hits, already adjusted).

**Motivation.** Complete the assignment before supplies run out.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.jemhadar-first::/stats/attacks/@name=Jem%E2%80%99Hadar%20plasma%20rifle/name}} | {{value:adversary.jemhadar-first::/stats/attacks/@name=Jem%E2%80%99Hadar%20plasma%20rifle/roll}} | {{value:adversary.jemhadar-first::/stats/attacks/@name=Jem%E2%80%99Hadar%20plasma%20rifle/on_hit}} | {{value:adversary.jemhadar-first::/stats/attacks/@name=Jem%E2%80%99Hadar%20plasma%20rifle/range}} |
| {{value:adversary.jemhadar-first::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.jemhadar-first::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.jemhadar-first::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.jemhadar-first::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.jemhadar-first::/stats/abilities/@heading=Shrouding./heading}}** {{value:adversary.jemhadar-first::/stats/abilities/@heading=Shrouding./text}}

**{{value:adversary.jemhadar-first::/stats/abilities/@heading=Read%20the%20ambush%20%C2%B7%20Passive./heading}}** {{value:adversary.jemhadar-first::/stats/abilities/@heading=Read%20the%20ambush%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.jemhadar-first::/stats/abilities/@heading=Redeploy%20%C2%B7%20Action./heading}}** {{value:adversary.jemhadar-first::/stats/abilities/@heading=Redeploy%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.jemhadar-first::/stats/abilities/@heading=Preserve%20the%20objective%20%C2%B7%201%20Threat./heading}}** {{value:adversary.jemhadar-first::/stats/abilities/@heading=Preserve%20the%20objective%20%C2%B7%201%20Threat./text}}

#### GM guidance

The First knows exactly how long the unit’s ketracel-white supply will last. A threatened supply can change the timetable. It never guarantees cooperation.
