---
id: adversary.obsidian-order-operative
type: adversary
title: Obsidian Order operative
summary: "A Cardassian intelligence operative who protects sources through compartmentalized records and controlled communications."
source: Personal Bestiary / Cardassian personnel
audience: gm
glossary: false
stats:
  keywords:
  - Elite
  - Cardassian
  - Cardassian Union
  - Obsidian Order
  - Intelligence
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
    on_hit: +10 Wound
    range: 2 zones
    damage_bonus: 10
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
  - heading: Compartmentalization · Passive.
    text: Gain +2 Competence to trace a leak or conceal a source in a report the operative
      controls.
    section: Passive abilities
    activation: passive
  - heading: Burn a channel · Action.
    text: Revoke a code or close a communications route under the operative’s control.
      Existing copies survive. Tell anyone monitoring the route when it went silent.
    section: Actions
    activation: action
  - heading: Call in a favor · 2 Threat.
    text: When the operative loses access to a location, a reachable contact with
      legitimate access offers one opportunity to enter or retrieve an item. Identify
      the contact’s route and give the PCs an opportunity to intervene. A sealed
      site with no such contact remains sealed.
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
  equipment_text: Cardassian phase-disruptor pistol (Energy).
  equipment_refs:
  - weapon.cardassian-phase-disruptor-pistol
---

# Obsidian Order operative

*Elite · Cardassian · Cardassian Union · Obsidian Order · Intelligence*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 10 | 9 | 18 | 24 | +4 | d8 |

**Equipment.** Cardassian phase-disruptor pistol (Energy).

**Motivation.** Keep a source’s identity out of the public record.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.obsidian-order-operative::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/name}} | {{value:adversary.obsidian-order-operative::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/roll}} | {{value:adversary.obsidian-order-operative::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/on_hit}} | {{value:adversary.obsidian-order-operative::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/range}} |
| {{value:adversary.obsidian-order-operative::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.obsidian-order-operative::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.obsidian-order-operative::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.obsidian-order-operative::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.obsidian-order-operative::/stats/abilities/@heading=Compartmentalization%20%C2%B7%20Passive./heading}}** {{value:adversary.obsidian-order-operative::/stats/abilities/@heading=Compartmentalization%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.obsidian-order-operative::/stats/abilities/@heading=Burn%20a%20channel%20%C2%B7%20Action./heading}}** {{value:adversary.obsidian-order-operative::/stats/abilities/@heading=Burn%20a%20channel%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.obsidian-order-operative::/stats/abilities/@heading=Call%20in%20a%20favor%20%C2%B7%202%20Threat./heading}}** {{value:adversary.obsidian-order-operative::/stats/abilities/@heading=Call%20in%20a%20favor%20%C2%B7%202%20Threat./text}}

#### GM guidance

The operative will sacrifice the investigation to keep one person’s identity out of a public hearing. Private verification or an independent custodian may secure cooperation.
