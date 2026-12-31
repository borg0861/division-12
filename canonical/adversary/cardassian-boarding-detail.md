---
id: adversary.cardassian-boarding-detail
type: adversary
title: Cardassian boarding detail
summary: "A coordinated Cardassian squad tasked with securing specified cargo or compartments."
source: Personal Bestiary / Cardassian personnel
audience: gm
glossary: false
stats:
  keywords:
  - Minion
  - Cardassian
  - Cardassian Union
  - Military
  - Boarding
  defense: 8
  health: 1
  major: 15
  severe: 21
  competence: 0
  save: d4
  attacks:
  - name: Disruptor rifle
    roll: d20
    attack_modifier: 0
    on_hit: +12 Wound
    range: 3 zones
    damage_bonus: 12
    damage_type: Wound
    equipment_ref: weapon.disruptor-rifle
  - name: Social pressure
    roll: d20
    attack_modifier: 0
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Two-person search · Passive.
    text: While one member searches, another can keep the entrance under observation.
      Drawing the sentry away leaves the searcher with a choice between the search
      and the door.
    section: Passive abilities
    activation: passive
  health_basis: per_member
  category: Minion
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  - rule.foundation-14-3-minion-squads-and-squadrons
  equipment_text: Disruptor rifle (Energy, Two-handed), medium armor (19/25 against
    protected hits, already adjusted).
  equipment_refs:
  - armor.medium-armor
  - weapon.disruptor-rifle
---

# Cardassian boarding detail

*Minion · Cardassian · Cardassian Union · Military · Boarding*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 8 | 1 each | 15 | 21 | +0 | d4 |

**Equipment.** Disruptor rifle (Energy, Two-handed), medium armor (19/25 against protected hits, already adjusted).

**Motivation.** Secure the items named in the order.

{{block:adversary.borg-maintenance-detail::b-fcc713b1cdcd59}}

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.cardassian-boarding-detail::/stats/attacks/@name=Disruptor%20rifle/name}} | {{value:adversary.cardassian-boarding-detail::/stats/attacks/@name=Disruptor%20rifle/roll}} | {{value:adversary.cardassian-boarding-detail::/stats/attacks/@name=Disruptor%20rifle/on_hit}} | {{value:adversary.cardassian-boarding-detail::/stats/attacks/@name=Disruptor%20rifle/range}} |
| {{value:adversary.cardassian-boarding-detail::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.cardassian-boarding-detail::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.cardassian-boarding-detail::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.cardassian-boarding-detail::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.cardassian-boarding-detail::/stats/abilities/@heading=Two-person%20search%20%C2%B7%20Passive./heading}}** {{value:adversary.cardassian-boarding-detail::/stats/abilities/@heading=Two-person%20search%20%C2%B7%20Passive./text}}

#### GM guidance

The detail has a list of objects to impound. Show the players what the order covers. The officer in charge will accept a sealed compartment under guard if moving the cargo is demonstrably unsafe.

Use one pooled Health track and one activation. One surviving member can target one distinct PC. Roll once for the whole squad. Ordinary misses from one attack Action cost the squad 1 Health total, even when other attacks in the Action hit. Blind misses inflict no injury. Armor changes injury severity, never the number of surviving members per mark.
