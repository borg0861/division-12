---
id: adversary.patrol-officer
type: adversary
title: Patrol officer
summary: "A Cardassian patrol officer who reconstructs ship movements and shares observed traffic information with reachable patrols."
source: Personal Bestiary / Cardassian personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Cardassian
  - Cardassian Union
  - Military
  - Patrol
  defense: 9
  health: 5
  major: 16
  severe: 22
  competence: 2
  save: d6
  attacks:
  - name: Cardassian phase-disruptor pistol
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +10 Wound
    range: 2 zones
    damage_bonus: 10
    damage_type: Wound
    equipment_ref: weapon.cardassian-phase-disruptor-pistol
  - name: Social pressure
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Traffic analysis · Passive.
    text: Gain +2 Competence to reconstruct a vessel’s course or compare a transponder
      history with traffic records.
    section: Passive abilities
    activation: passive
  - heading: Notify the next post · 1 Threat.
    text: When a vessel leaves the checkpoint, transmit its last observed course to
      a reachable patrol. The patrol receives only what the officer knows. A successful
      escape from the first checkpoint stands.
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
  equipment_text: Cardassian phase-disruptor pistol (Energy).
  equipment_refs:
  - weapon.cardassian-phase-disruptor-pistol
---

# Patrol officer

*Standard · Cardassian · Cardassian Union · Military · Patrol*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Equipment.** Cardassian phase-disruptor pistol (Energy).

**Motivation.** Resolve an unexplained course change before handing over the watch.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.patrol-officer::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/name}} | {{value:adversary.patrol-officer::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/roll}} | {{value:adversary.patrol-officer::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/on_hit}} | {{value:adversary.patrol-officer::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/range}} |
| {{value:adversary.patrol-officer::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.patrol-officer::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.patrol-officer::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.patrol-officer::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.patrol-officer::/stats/abilities/@heading=Traffic%20analysis%20%C2%B7%20Passive./heading}}** {{value:adversary.patrol-officer::/stats/abilities/@heading=Traffic%20analysis%20%C2%B7%20Passive./text}}

#### Threat abilities

**{{value:adversary.patrol-officer::/stats/abilities/@heading=Notify%20the%20next%20post%20%C2%B7%201%20Threat./heading}}** {{value:adversary.patrol-officer::/stats/abilities/@heading=Notify%20the%20next%20post%20%C2%B7%201%20Threat./text}}

#### GM guidance

The officer needs an explanation for a course deviation before the next watch arrives. A distress log may be enough. Ask who transmitted it and when.
