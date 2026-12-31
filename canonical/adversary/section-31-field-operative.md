---
id: adversary.section-31-field-operative
type: adversary
title: Section 31 field operative
summary: "A covert operative who uses prepared credentials and alternate couriers to obtain a sample before isolation."
source: Personal Bestiary / Civilian and covert personnel
audience: gm
glossary: false
stats:
  keywords:
  - Elite
  - Section 31
  - Covert acquisition
  defense: 10
  health: 9
  major: 18
  severe: 24
  competence: 4
  save: d8
  attacks:
  - name: Type-1 cricket phaser
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +8 Stress
    range: 1 zone
    damage_bonus: 8
    damage_type: Stress
    equipment_ref: weapon.type-1-cricket-phaser
  - name: Social pressure
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Borrowed access · Passive.
    text: Gain +2 Competence to maintain a prepared cover under routine scrutiny.
      Establish the real limits of its credentials. The operative cannot access a
      classified holding merely by claiming an inspection.
    section: Passive abilities
    activation: passive
  - heading: Take a sample · Action.
    text: Use an available tool to collect material within reach. Describe the trace
      left behind. Allow intervention if observed. A fragment may lack the original
      object’s exceptional properties.
    section: Actions
    activation: action
  - heading: Second courier · 2 Threat.
    text: When a handoff is interrupted, reveal a previously positioned courier with
      a plausible route and a recognizable signal. The courier must still acquire
      the sample and escape. The PCs retain anything they secured.
    section: Threat abilities
    activation: threat
    threat_cost: 2
  category: Elite
  health_basis: fixed
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  - rule.threat
  equipment_text: Type-1 cricket phaser (Energy, Concealable, stun only) and credentials
    for a specific cover assignment.
  equipment_refs:
  - weapon.type-1-cricket-phaser
---

# Section 31 field operative

*Elite · Section 31 · Covert acquisition*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 10 | 9 | 18 | 24 | +4 | d8 |

**Equipment.** Type-1 cricket phaser (Energy, Concealable, stun only) and credentials for a specific cover assignment.

**Motivation.** Obtain a working sample before Special Collections isolates it.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.section-31-field-operative::/stats/attacks/@name=Type-1%20cricket%20phaser/name}} | {{value:adversary.section-31-field-operative::/stats/attacks/@name=Type-1%20cricket%20phaser/roll}} | {{value:adversary.section-31-field-operative::/stats/attacks/@name=Type-1%20cricket%20phaser/on_hit}} | {{value:adversary.section-31-field-operative::/stats/attacks/@name=Type-1%20cricket%20phaser/range}} |
| {{value:adversary.section-31-field-operative::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.section-31-field-operative::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.section-31-field-operative::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.section-31-field-operative::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.section-31-field-operative::/stats/abilities/@heading=Borrowed%20access%20%C2%B7%20Passive./heading}}** {{value:adversary.section-31-field-operative::/stats/abilities/@heading=Borrowed%20access%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.section-31-field-operative::/stats/abilities/@heading=Take%20a%20sample%20%C2%B7%20Action./heading}}** {{value:adversary.section-31-field-operative::/stats/abilities/@heading=Take%20a%20sample%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.section-31-field-operative::/stats/abilities/@heading=Second%20courier%20%C2%B7%202%20Threat./heading}}** {{value:adversary.section-31-field-operative::/stats/abilities/@heading=Second%20courier%20%C2%B7%202%20Threat./text}}

#### GM guidance

Decide which page is missing from the operative’s briefing. Showing them the casualty record may change the mission, especially if someone they trust signed the original isolation order.
