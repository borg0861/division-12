---
id: adversary.gorn-commander
type: adversary
title: Gorn commander
summary: "A territorial Gorn commander who reads terrain, blocks approaches, and seeks to restore a disputed boundary."
source: Personal Bestiary / Gorn encounters
audience: gm
glossary: false
stats:
  keywords:
  - Solo
  - Gorn
  - Command
  - Territorial
  defense: 11
  health: 5
  major: 20
  severe: 25
  competence: 6
  save: d10
  attacks:
  - name: Claws
    roll: d20 + 6
    attack_modifier: 6
    on_hit: +6 Wound
    range: Engaged
    damage_bonus: 6
    damage_type: Wound
  - name: Social pressure
    roll: d20 + 6
    attack_modifier: 6
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Read the ground · Passive.
    text: Gain +2 Competence to recognize a trap, identify disturbed terrain or reconstruct
      a route.
    section: Passive abilities
    activation: passive
  - heading: Shake It Off · Passive.
    text: At the beginning of a turn, even while Incapacitated, lose 2 Health without
      mitigation to clear one Condition the NPC could reasonably overcome. No
      Action, Threat or save is required. Physical obstacles still apply.
    section: Passive abilities
    activation: passive
  - heading: Block the approach · Action.
    text: Move a heavy, accessible obstacle across a narrow route. This can create
      cover or close the path as the terrain supports. Anyone in danger can act to
      avoid being trapped. The obstacle remains until moved or bypassed.
    section: Actions
    activation: action
  - heading: Seize · 2 Threat.
    text: After a claw hit, also inflict Grappled if the commander has a free hand
      and can maintain the hold. Use §3.1 for escape and relative strength. Releasing
      the target ends the hold.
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
---

# Gorn commander

*Solo · Gorn · Command · Territorial*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 11 | 5 per PC | 20 | 25 | +6 | d10 |

**Motivation.** Restore a marker and prevent further incursions.

{{block:adversary.border-commander::b-09646c19cb1468}}

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.gorn-commander::/stats/attacks/@name=Claws/name}} | {{value:adversary.gorn-commander::/stats/attacks/@name=Claws/roll}} | {{value:adversary.gorn-commander::/stats/attacks/@name=Claws/on_hit}} | {{value:adversary.gorn-commander::/stats/attacks/@name=Claws/range}} |
| {{value:adversary.gorn-commander::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.gorn-commander::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.gorn-commander::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.gorn-commander::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.gorn-commander::/stats/abilities/@heading=Read%20the%20ground%20%C2%B7%20Passive./heading}}** {{value:adversary.gorn-commander::/stats/abilities/@heading=Read%20the%20ground%20%C2%B7%20Passive./text}}

**{{value:adversary.gorn-commander::/stats/abilities/@heading=Shake%20It%20Off%20%C2%B7%20Passive./heading}}** {{value:adversary.gorn-commander::/stats/abilities/@heading=Shake%20It%20Off%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.gorn-commander::/stats/abilities/@heading=Block%20the%20approach%20%C2%B7%20Action./heading}}** {{value:adversary.gorn-commander::/stats/abilities/@heading=Block%20the%20approach%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.gorn-commander::/stats/abilities/@heading=Seize%20%C2%B7%202%20Threat./heading}}** {{value:adversary.gorn-commander::/stats/abilities/@heading=Seize%20%C2%B7%202%20Threat./text}}

#### GM guidance

An expedition has dismantled a marker it believed was abandoned. The commander wants it replaced and the next survey team warned. Show the PCs an intact marker before the first confrontation. Repeated markings can reveal the boundary even without a shared language.

For four PCs use 20 Health and two complete turns. In a social confrontation the commander may accept restitution, withdraw a challenge or agree to a meeting. Defeat never dictates the beliefs of an entire people.
