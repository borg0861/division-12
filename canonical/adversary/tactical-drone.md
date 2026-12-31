---
id: adversary.tactical-drone
type: adversary
title: Tactical drone
summary: "A Borg security drone with adaptive shielding that restrains intruders and holds a protected approach."
source: Personal Bestiary / Borg personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Borg
  - Collective
  - Security
  defense: 9
  health: 5
  major: 16
  severe: 22
  competence: 2
  save: d6
  attacks:
  - name: Reinforced arm
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +6 Wound
    range: Engaged
    damage_bonus: 6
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
  - heading: Restrain · Action.
    text: Use the normal grapple rules. Moving a captive depends on relative strength.
      A separate drone must spend its own Action to inject the captive.
    section: Actions
    activation: action
  - heading: Brace · 1 Threat.
    text: When the drone takes position in a narrow passage, create a d4 Advantage
      to hold that position while it remains braced. A different approach can bypass
      it.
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

# Tactical drone

*Standard · Borg · Collective · Security*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Motivation.** Hold the approach and restrain intruders.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.tactical-drone::/stats/attacks/@name=Reinforced%20arm/name}} | {{value:adversary.tactical-drone::/stats/attacks/@name=Reinforced%20arm/roll}} | {{value:adversary.tactical-drone::/stats/attacks/@name=Reinforced%20arm/on_hit}} | {{value:adversary.tactical-drone::/stats/attacks/@name=Reinforced%20arm/range}} |

#### Passive abilities

{{block:adversary.assimilation-drone::b-3160d7f1dfe63c}}

#### Actions

**{{value:adversary.tactical-drone::/stats/abilities/@heading=Restrain%20%C2%B7%20Action./heading}}** {{value:adversary.tactical-drone::/stats/abilities/@heading=Restrain%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.tactical-drone::/stats/abilities/@heading=Brace%20%C2%B7%201%20Threat./heading}}** {{value:adversary.tactical-drone::/stats/abilities/@heading=Brace%20%C2%B7%201%20Threat./text}}

#### GM guidance

Secure the approach. Position the drone between the PCs and the device it protects.
