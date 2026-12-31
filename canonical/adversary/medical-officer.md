---
id: adversary.medical-officer
type: adversary
title: Medical officer
summary: "A Starfleet clinician who provides professional care, safeguards patient privacy, and advocates for patients’ interests."
source: Personal Bestiary / Starfleet personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Starfleet
  - Medicine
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
  - heading: Clinical judgment · Passive.
    text: Gain +2 Competence on clinical assessments and professional treatment, including
      psychological care.
    section: Passive abilities
    activation: passive
  - heading: Protected interview · Action.
    text: With the patient’s consent, establish a private channel or clear an accessible
      treatment space. Identify who can still hear the conversation. An officer can
      protect privacy without controlling the patient’s answers.
    section: Actions
    activation: action
  category: Standard
  health_basis: fixed
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  equipment_text: Type-2 phaser (Energy, Versatile) when issued, medical tricorder.
  equipment_refs:
  - technology.technology-medical-tricorder
  - weapon.type-2-phaser
---

# Medical officer

*Standard · Starfleet · Medicine*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Equipment.** Type-2 phaser (Energy, Versatile) when issued, medical tricorder.

**Motivation.** Respect the patient’s wishes while protecting their health.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.medical-officer::/stats/attacks/@name=Type-2%20phaser/name}} | {{value:adversary.medical-officer::/stats/attacks/@name=Type-2%20phaser/roll}} | {{value:adversary.medical-officer::/stats/attacks/@name=Type-2%20phaser/on_hit}} | {{value:adversary.medical-officer::/stats/attacks/@name=Type-2%20phaser/range}} |
| {{value:adversary.medical-officer::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.medical-officer::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.medical-officer::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.medical-officer::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.medical-officer::/stats/abilities/@heading=Clinical%20judgment%20%C2%B7%20Passive./heading}}** {{value:adversary.medical-officer::/stats/abilities/@heading=Clinical%20judgment%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.medical-officer::/stats/abilities/@heading=Protected%20interview%20%C2%B7%20Action./heading}}** {{value:adversary.medical-officer::/stats/abilities/@heading=Protected%20interview%20%C2%B7%20Action./text}}

#### GM guidance

A patient wants to testify but cannot safely leave isolation. A remote interview with informed consent may satisfy everyone.
