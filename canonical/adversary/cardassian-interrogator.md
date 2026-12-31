---
id: adversary.cardassian-interrogator
type: adversary
title: Cardassian interrogator
summary: "A military intelligence specialist who tests testimony against evidence and exposes contradictions before an audience."
source: Personal Bestiary / Cardassian personnel
audience: gm
glossary: false
stats:
  keywords:
  - Elite
  - Cardassian
  - Cardassian Union
  - Military intelligence
  defense: 10
  health: 9
  major: 18
  severe: 24
  competence: 4
  save: d8
  attacks:
  - name: Cardassian phase-disruptor pistol
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +8 Wound
    range: 2 zones
    damage_bonus: 8
    damage_type: Wound
    equipment_ref: weapon.cardassian-phase-disruptor-pistol
  - name: Social pressure
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Compare testimony · Passive.
    text: Gain +2 Competence when comparing accounts to identify a discrepancy. A
      discrepancy alone cannot establish deliberate deception.
    section: Passive abilities
    activation: passive
  - heading: Put it on the record · Action.
    text: Present an established contradiction to an audience that can act on it.
      Resolve one social attack if exposing it advances the agreed stakes. Use the
      ordinary leverage rules. The player chooses whether their PC answers.
    section: Actions
    activation: action
  - heading: Produce the original · 1 Threat.
    text: When a speaker relies on an incomplete quotation, produce an accessible
      source already established in the scene. Reveal the relevant omitted passage
      to everyone. If the full context favors the PCs, honor it.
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
  equipment_text: Cardassian phase-disruptor pistol (Energy).
  equipment_refs:
  - weapon.cardassian-phase-disruptor-pistol
---

# Cardassian interrogator

*Elite · Cardassian · Cardassian Union · Military intelligence*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 10 | 9 | 18 | 24 | +4 | d8 |

**Equipment.** Cardassian phase-disruptor pistol (Energy).

**Motivation.** Obtain an answer that will stand up to scrutiny.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.cardassian-interrogator::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/name}} | {{value:adversary.cardassian-interrogator::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/roll}} | {{value:adversary.cardassian-interrogator::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/on_hit}} | {{value:adversary.cardassian-interrogator::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/range}} |
| {{value:adversary.cardassian-interrogator::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.cardassian-interrogator::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.cardassian-interrogator::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.cardassian-interrogator::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.cardassian-interrogator::/stats/abilities/@heading=Compare%20testimony%20%C2%B7%20Passive./heading}}** {{value:adversary.cardassian-interrogator::/stats/abilities/@heading=Compare%20testimony%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.cardassian-interrogator::/stats/abilities/@heading=Put%20it%20on%20the%20record%20%C2%B7%20Action./heading}}** {{value:adversary.cardassian-interrogator::/stats/abilities/@heading=Put%20it%20on%20the%20record%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.cardassian-interrogator::/stats/abilities/@heading=Produce%20the%20original%20%C2%B7%201%20Threat./heading}}** {{value:adversary.cardassian-interrogator::/stats/abilities/@heading=Produce%20the%20original%20%C2%B7%201%20Threat./text}}

#### GM guidance

Write down one fact the interrogator already knows and one question they need answered. Let the players hear the difference. An interrogator who asks why the shuttle returned at 0310 has just revealed access to the landing log.
