---
id: adversary.special-collections-agent
type: adversary
title: Special Collections agent
summary: "A Division 12 specialist who assesses artifact behavior and arranges secure containment or transfer while protecting witnesses."
source: Personal Bestiary / Starfleet personnel
audience: gm
glossary: false
stats:
  keywords:
  - Elite
  - Starfleet
  - Division 12
  - Special Collections
  defense: 10
  health: 9
  major: 18
  severe: 24
  competence: 4
  save: d8
  attacks:
  - name: Type-2 phaser
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +10 Stress or Wound
    range: 2 zones
    damage_bonus: 10
    damage_type: Stress or Wound
    equipment_ref: weapon.type-2-phaser
  - name: Social pressure
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Custody specialist · Passive.
    text: Gain +2 Competence to recognize known artifact behavior, verify handling
      records or assess a proposed containment method. The agent can mistake an unfamiliar
      anomaly for a known one.
    section: Passive abilities
    activation: passive
  - heading: Secure transfer · Action.
    text: Apply an established suppression or containment method using the necessary
      equipment and access. Resolve interference or uncertainty normally. If a PC
      can intervene, give them that opportunity before the transfer is complete.
    section: Actions
    activation: action
  - heading: Alternate collection point · 2 Threat.
    text: When the planned route becomes unusable, reveal a plausible previously arranged
      secure pickup nearby. Specify where it is and who controls it. The agent must
      still reach it with the object. A blocked transporter stays blocked.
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
  equipment_text: Type-2 phaser (Energy, Versatile) when issued, mission-specific
    containment equipment when issued.
  equipment_refs:
  - weapon.type-2-phaser
---

# Special Collections agent

*Elite · Starfleet · Division 12 · Special Collections*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 10 | 9 | 18 | 24 | +4 | d8 |

**Equipment.** Type-2 phaser (Energy, Versatile) when issued, mission-specific containment equipment when issued.

**Motivation.** Secure the anomaly and protect a witness’s identity.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.special-collections-agent::/stats/attacks/@name=Type-2%20phaser/name}} | {{value:adversary.special-collections-agent::/stats/attacks/@name=Type-2%20phaser/roll}} | {{value:adversary.special-collections-agent::/stats/attacks/@name=Type-2%20phaser/on_hit}} | {{value:adversary.special-collections-agent::/stats/attacks/@name=Type-2%20phaser/range}} |
| {{value:adversary.special-collections-agent::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.special-collections-agent::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.special-collections-agent::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.special-collections-agent::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.special-collections-agent::/stats/abilities/@heading=Custody%20specialist%20%C2%B7%20Passive./heading}}** {{value:adversary.special-collections-agent::/stats/abilities/@heading=Custody%20specialist%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.special-collections-agent::/stats/abilities/@heading=Secure%20transfer%20%C2%B7%20Action./heading}}** {{value:adversary.special-collections-agent::/stats/abilities/@heading=Secure%20transfer%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.special-collections-agent::/stats/abilities/@heading=Alternate%20collection%20point%20%C2%B7%202%20Threat./heading}}** {{value:adversary.special-collections-agent::/stats/abilities/@heading=Alternate%20collection%20point%20%C2%B7%202%20Threat./text}}

#### GM guidance

The agent has orders to recover an object without exposing a witness’s identity. The PCs can offer witnessed containment, an authorized handoff or a safer documented alternative. Induction does not authorize unlawful seizure.
