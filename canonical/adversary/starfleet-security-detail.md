---
id: adversary.starfleet-security-detail
type: adversary
title: Starfleet security detail
summary: "A Starfleet security squad that maintains overlapping observation at a checkpoint while permitting authorized transfers."
source: Personal Bestiary / Starfleet personnel
audience: gm
glossary: false
stats:
  keywords:
  - Minion
  - Starfleet
  - Security
  defense: 8
  health: 1
  major: 15
  severe: 21
  competence: 0
  save: d4
  attacks:
  - name: Type-2 phaser
    roll: d20
    attack_modifier: 0
    on_hit: +10 Stress or Wound
    range: 2 zones
    damage_bonus: 10
    damage_type: Stress or Wound
    equipment_ref: weapon.type-2-phaser
  - name: Social pressure
    roll: d20
    attack_modifier: 0
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Relief watch · Passive.
    text: While two members can observe the same checkpoint, distracting one leaves
      the second watching. Splitting the detail or cutting the sightline removes that
      coverage.
    section: Passive abilities
    activation: passive
  health_basis: per_member
  category: Minion
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  - rule.foundation-14-3-minion-squads-and-squadrons
  equipment_text: Type-2 phaser (Energy, Versatile) when issued.
  equipment_refs:
  - weapon.type-2-phaser
---

# Starfleet security detail

*Minion · Starfleet · Security*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 8 | 1 each | 15 | 21 | +0 | d4 |

**Equipment.** Type-2 phaser (Energy, Versatile) when issued.

**Motivation.** Keep unauthorized traffic out while allowing essential transfers.

{{block:adversary.borg-maintenance-detail::b-fcc713b1cdcd59}}

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.starfleet-security-detail::/stats/attacks/@name=Type-2%20phaser/name}} | {{value:adversary.starfleet-security-detail::/stats/attacks/@name=Type-2%20phaser/roll}} | {{value:adversary.starfleet-security-detail::/stats/attacks/@name=Type-2%20phaser/on_hit}} | {{value:adversary.starfleet-security-detail::/stats/attacks/@name=Type-2%20phaser/range}} |
| {{value:adversary.starfleet-security-detail::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.starfleet-security-detail::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.starfleet-security-detail::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.starfleet-security-detail::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.starfleet-security-detail::/stats/abilities/@heading=Relief%20watch%20%C2%B7%20Passive./heading}}** {{value:adversary.starfleet-security-detail::/stats/abilities/@heading=Relief%20watch%20%C2%B7%20Passive./text}}

#### GM guidance

The detail has orders to stop traffic through a particular access point. Give the players the exact boundary. A quarantine that bars people may still allow a sample to pass through a sealed transfer hatch.

Run one pool and one activation. Carry excess damage across members. Assign at most one distinct PC per survivor and roll once for all targets. Four crew at 4 Health reduced by a Major injury have two members left and can attack two different PCs. Ordinary misses from one attack Action cost the squad 1 Health total, even when other attacks in the Action hit. Blind misses inflict no injury ([§14.3](ref:rule.foundation-14-3-minion-squads-and-squadrons)).
