---
id: adversary.vinculum-custodian
type: adversary
title: Vinculum custodian
summary: "A Borg network specialist who traces disruptions, restores working links, and can reveal an existing secondary relay."
source: Personal Bestiary / Borg personnel
audience: gm
glossary: false
stats:
  keywords:
  - Elite
  - Borg
  - Collective
  - Network defense
  defense: 10
  health: 9
  major: 18
  severe: 24
  competence: 4
  save: d8
  attacks:
  - name: Tool arm
    roll: d20 + 4
    attack_modifier: 4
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
  - heading: Network diagnostics · Passive.
    text: Gain +2 Competence to trace a local disruption to its source.
    section: Passive abilities
    activation: passive
  - heading: Reconnect · Action.
    text: Restore a disrupted link using an accessible working path. If the PCs
      physically destroyed the relay, the custodian needs a replacement or another
      path. Reconnecting grants no attack or adaptation tick.
    section: Actions
    activation: action
  - heading: Alternate path · 2 Threat.
    text: When the primary link goes down, reveal an existing secondary relay and
      its location. It still needs to be brought online. The PCs retain the opportunity
      to disable it.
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

# Vinculum custodian

*Elite · Borg · Collective · Network defense*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 10 | 9 | 18 | 24 | +4 | d8 |

**Motivation.** Identify the disruption and restore the link.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.vinculum-custodian::/stats/attacks/@name=Tool%20arm/name}} | {{value:adversary.vinculum-custodian::/stats/attacks/@name=Tool%20arm/roll}} | {{value:adversary.vinculum-custodian::/stats/attacks/@name=Tool%20arm/on_hit}} | {{value:adversary.vinculum-custodian::/stats/attacks/@name=Tool%20arm/range}} |

#### Passive abilities

{{block:adversary.assimilation-drone::b-3160d7f1dfe63c}}

**{{value:adversary.vinculum-custodian::/stats/abilities/@heading=Network%20diagnostics%20%C2%B7%20Passive./heading}}** {{value:adversary.vinculum-custodian::/stats/abilities/@heading=Network%20diagnostics%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.vinculum-custodian::/stats/abilities/@heading=Reconnect%20%C2%B7%20Action./heading}}** {{value:adversary.vinculum-custodian::/stats/abilities/@heading=Reconnect%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.vinculum-custodian::/stats/abilities/@heading=Alternate%20path%20%C2%B7%202%20Threat./heading}}** {{value:adversary.vinculum-custodian::/stats/abilities/@heading=Alternate%20path%20%C2%B7%202%20Threat./text}}

#### GM guidance

Keep the link intact. Show which relay the custodian reaches for first.
