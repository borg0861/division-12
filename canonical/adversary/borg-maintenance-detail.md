---
id: adversary.borg-maintenance-detail
type: adversary
title: Borg maintenance detail
summary: "A Borg repair squad that shares adaptation progress and restores local systems with compatible components."
source: Personal Bestiary / Borg personnel
audience: gm
glossary: false
stats:
  keywords:
  - Minion
  - Borg
  - Collective
  - Engineering
  defense: 8
  health: 1
  major: 15
  severe: 21
  competence: 0
  save: d4
  attacks:
  - name: Tool arm
    roll: d20
    attack_modifier: 0
    on_hit: +4 Wound
    range: Engaged
    damage_bonus: 4
    damage_type: Wound
  abilities:
  - heading: Adaptive shielding · Shared Passive (§16.7).
    text: Connected drones share progress against each Energy configuration. The first
      configuration takes three damaging Actions to defeat, the next two, then one
      per new modulation. Resolve the whole Action first. Even an ordinary miss counts
      if it deals damage. A fully mitigated injury contributes nothing. Once adapted,
      ignore that configuration’s damage including misses. Changing targets does not
      reset progress. Remodulation, interference with the link and Projectile or ordinary
      melee weapons give the crew distinct options.
    section: Passive abilities
    activation: passive
    shared: true
  - heading: Replace the component · Action.
    text: The detail installs a compatible replacement within reach. State which local
      function returns. If the repair is contested, PCs can interrupt through ordinary
      action resolution. The squad cannot attack during that same Action.
    section: Actions
    activation: action
  health_basis: per_member
  category: Minion
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  - rule.foundation-14-3-minion-squads-and-squadrons
  - rule.foundation-16-7-technological-adaptation
  exceptional_mechanics:
  - kind: adaptation
    text: Connected drones share progress against each Energy configuration. The first
      configuration takes three damaging Actions to defeat, the next two, then one
      per new modulation. Resolve the whole Action first. Even an ordinary miss counts
      if it deals damage. A fully mitigated injury contributes nothing. Once adapted,
      ignore that configuration’s damage including misses. Changing targets does not
      reset progress. Remodulation, interference with the link and Projectile or ordinary
      melee weapons give the crew distinct options.
    rule_ref: rule.foundation-16-7-technological-adaptation
---

# Borg maintenance detail

*Minion · Borg · Collective · Engineering*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 8 | 1 each | 15 | 21 | +0 | d4 |

**Motivation.** Restore the connection and resume the assigned task.

**Squad.** One pooled Health track and one activation per round. Carry excess damage across members. Assign one distinct target per surviving member at most. Roll once for all targets. All ordinary misses from one attack Action against the squad inflict one Minor injury total, even if other attacks in that Action hit. Assign the injury to a missed target and deduct 1 Health from the pool once. Resolve hits normally. Blind misses inflict no injury. <!-- owned:b-fcc713b1cdcd59 -->

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.borg-maintenance-detail::/stats/attacks/@name=Tool%20arm/name}} | {{value:adversary.borg-maintenance-detail::/stats/attacks/@name=Tool%20arm/roll}} | {{value:adversary.borg-maintenance-detail::/stats/attacks/@name=Tool%20arm/on_hit}} | {{value:adversary.borg-maintenance-detail::/stats/attacks/@name=Tool%20arm/range}} |

#### Passive abilities

{{block:adversary.assimilation-drone::b-3160d7f1dfe63c}}

#### Actions

**{{value:adversary.borg-maintenance-detail::/stats/abilities/@heading=Replace%20the%20component%20%C2%B7%20Action./heading}}** {{value:adversary.borg-maintenance-detail::/stats/abilities/@heading=Replace%20the%20component%20%C2%B7%20Action./text}}

#### GM guidance

The team shares one activation and one Health pool. A single Energy Action that defeats three drones still adds at most one adaptation tick.
