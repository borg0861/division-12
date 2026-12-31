---
id: adversary.house-retainer
type: adversary
title: House retainer
summary: "A Klingon attendant who honors witnessed agreements and can call on witnesses to verify their terms."
source: Personal Bestiary / Klingon and Romulan personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Klingon
  - Klingon Empire
  - House service
  defense: 9
  health: 5
  major: 16
  severe: 22
  competence: 2
  save: d6
  attacks:
  - name: Klingon disruptor
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +10 Wound
    range: 2 zones
    damage_bonus: 10
    damage_type: Wound
    equipment_ref: weapon.klingon-disruptor
  - name: Social pressure
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Witness to the terms · Passive.
    text: Gain +2 Competence to recall the wording, witnesses or customary terms of
      an agreement the retainer helped arrange.
    section: Passive abilities
    activation: passive
  - heading: Name a witness · 1 Threat.
    text: When an oath is disputed, bring a reachable witness into the conversation.
      Establish what they actually saw. The witness may corroborate a PC.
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
  equipment_text: Klingon disruptor (Energy).
  equipment_refs:
  - weapon.klingon-disruptor
---

# House retainer

*Standard · Klingon · Klingon Empire · House service*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Equipment.** Klingon disruptor (Energy).

**Motivation.** Honor a witnessed promise.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.house-retainer::/stats/attacks/@name=Klingon%20disruptor/name}} | {{value:adversary.house-retainer::/stats/attacks/@name=Klingon%20disruptor/roll}} | {{value:adversary.house-retainer::/stats/attacks/@name=Klingon%20disruptor/on_hit}} | {{value:adversary.house-retainer::/stats/attacks/@name=Klingon%20disruptor/range}} |
| {{value:adversary.house-retainer::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.house-retainer::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.house-retainer::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.house-retainer::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.house-retainer::/stats/abilities/@heading=Witness%20to%20the%20terms%20%C2%B7%20Passive./heading}}** {{value:adversary.house-retainer::/stats/abilities/@heading=Witness%20to%20the%20terms%20%C2%B7%20Passive./text}}

#### Threat abilities

**{{value:adversary.house-retainer::/stats/abilities/@heading=Name%20a%20witness%20%C2%B7%201%20Threat./heading}}** {{value:adversary.house-retainer::/stats/abilities/@heading=Name%20a%20witness%20%C2%B7%201%20Threat./text}}

#### GM guidance

Ask who witnessed the retainer’s oath. A public release from that person might resolve a confrontation that private assurances cannot.
