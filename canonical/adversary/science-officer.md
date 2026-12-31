---
id: adversary.science-officer
type: adversary
title: Science officer
summary: "A Starfleet scientist who preserves evidence, compares measurements, and tests specific sources of experimental error."
source: Personal Bestiary / Starfleet personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Starfleet
  - Science
  defense: 9
  health: 5
  major: 16
  severe: 22
  competence: 2
  save: d6
  attacks:
  - name: Type-2 phaser
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +8 Stress or Wound
    range: 2 zones
    damage_bonus: 8
    damage_type: Stress or Wound
    equipment_ref: weapon.type-2-phaser
  - name: Social pressure
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Independent analysis · Passive.
    text: Gain +2 Competence to compare sensor records, identify contamination or
      reproduce a measurement.
    section: Passive abilities
    activation: passive
  - heading: Control sample · Action.
    text: Use an accessible reference sample or independent instrument to test one
      specific source of error. If successful, establish whether that error explains
      the reading. In an investigation, count it as a clue only if it meets the ordinary
      clue rules. The test cannot establish a cause beyond the evidence.
    section: Actions
    activation: action
  category: Standard
  health_basis: fixed
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  equipment_text: Type-2 phaser (Energy, Versatile) when issued, general tricorder.
  equipment_refs:
  - technology.technology-tricorder
  - weapon.type-2-phaser
---

# Science officer

*Standard · Starfleet · Science*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Equipment.** Type-2 phaser (Energy, Versatile) when issued, general tricorder.

**Motivation.** Preserve a reading another investigator can reproduce.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.science-officer::/stats/attacks/@name=Type-2%20phaser/name}} | {{value:adversary.science-officer::/stats/attacks/@name=Type-2%20phaser/roll}} | {{value:adversary.science-officer::/stats/attacks/@name=Type-2%20phaser/on_hit}} | {{value:adversary.science-officer::/stats/attacks/@name=Type-2%20phaser/range}} |
| {{value:adversary.science-officer::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.science-officer::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.science-officer::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.science-officer::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.science-officer::/stats/abilities/@heading=Independent%20analysis%20%C2%B7%20Passive./heading}}** {{value:adversary.science-officer::/stats/abilities/@heading=Independent%20analysis%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.science-officer::/stats/abilities/@heading=Control%20sample%20%C2%B7%20Action./heading}}** {{value:adversary.science-officer::/stats/abilities/@heading=Control%20sample%20%C2%B7%20Action./text}}

#### GM guidance

The officer wants a second reading before anyone transports a specimen. An independent observation or a recording of the undisturbed site may be sufficient.
