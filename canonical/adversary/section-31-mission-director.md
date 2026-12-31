---
id: adversary.section-31-mission-director
type: adversary
title: Section 31 mission director
summary: "A covert commander who controls restricted briefings and directs an established artifact experiment despite a pending recall."
source: Personal Bestiary / Civilian and covert personnel
audience: gm
glossary: false
stats:
  keywords:
  - Solo
  - Section 31
  - Covert command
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
    on_hit: +10 Stress or Wound
    range: 2 zones
    damage_bonus: 10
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
  - heading: Compartmented briefing · Passive.
    text: Gain +2 Competence to determine which recipient disclosed a restricted detail.
      Record which detail each recipient actually received.
    section: Passive abilities
    activation: passive
  - heading: Authorize the trial · Action.
    text: Direct an available team to begin one feasible step of an established experiment.
      State what changes and how the crew could interrupt the next step. Apply ordinary
      clock progress. This grants no additional activation or attack.
    section: Actions
    activation: action
  - heading: Disclose the cost · 1 Threat.
    text: When the PCs request a halt, put a reachable beneficiary of the proposed
      experiment on the channel. Give them one concrete reason to want it continued.
      They may change their mind.
    section: Threat abilities
    activation: threat
    threat_cost: 1
  - heading: Divert the team · 2 Threat.
    text: When the primary site is secured, redirect a reachable team to a previously
      established alternate site. Reveal a trace of the order. The team loses access
      to the first site’s equipment and must obtain any missing resources before continuing.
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
  equipment_text: Type-2 phaser (Energy, Versatile) and a secure channel to a field
    team.
  equipment_refs:
  - weapon.type-2-phaser
---

# Section 31 mission director

*Solo · Section 31 · Covert command*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 11 | 5 per PC | 20 | 25 | +6 | d10 |

**Equipment.** Type-2 phaser (Energy, Versatile) and a secure channel to a field team.

**Motivation.** Demonstrate a strategic use for the artifact before a lawful recall reaches the team.

{{block:adversary.border-commander::b-09646c19cb1468}}

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.section-31-mission-director::/stats/attacks/@name=Type-2%20phaser/name}} | {{value:adversary.section-31-mission-director::/stats/attacks/@name=Type-2%20phaser/roll}} | {{value:adversary.section-31-mission-director::/stats/attacks/@name=Type-2%20phaser/on_hit}} | {{value:adversary.section-31-mission-director::/stats/attacks/@name=Type-2%20phaser/range}} |
| {{value:adversary.section-31-mission-director::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.section-31-mission-director::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.section-31-mission-director::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.section-31-mission-director::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.section-31-mission-director::/stats/abilities/@heading=Compartmented%20briefing%20%C2%B7%20Passive./heading}}** {{value:adversary.section-31-mission-director::/stats/abilities/@heading=Compartmented%20briefing%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.section-31-mission-director::/stats/abilities/@heading=Authorize%20the%20trial%20%C2%B7%20Action./heading}}** {{value:adversary.section-31-mission-director::/stats/abilities/@heading=Authorize%20the%20trial%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.section-31-mission-director::/stats/abilities/@heading=Disclose%20the%20cost%20%C2%B7%201%20Threat./heading}}** {{value:adversary.section-31-mission-director::/stats/abilities/@heading=Disclose%20the%20cost%20%C2%B7%201%20Threat./text}}

**{{value:adversary.section-31-mission-director::/stats/abilities/@heading=Divert%20the%20team%20%C2%B7%202%20Threat./heading}}** {{value:adversary.section-31-mission-director::/stats/abilities/@heading=Divert%20the%20team%20%C2%B7%202%20Threat./text}}

#### GM guidance

Use a Solo only when the director can act on several fronts. A verified order can strip away legitimate support. Continuing in defiance of it exposes the director to consequences. Record what evidence survives.
