---
id: adversary.assimilation-drone
type: adversary
title: Assimilation drone
summary: "A Borg drone with adaptive shielding that tracks infected subjects and injects nanoprobes to begin assimilation."
source: Personal Bestiary / Borg personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Borg
  - Collective
  - Assimilation
  defense: 9
  health: 5
  major: 16
  severe: 22
  competence: 2
  save: d6
  attacks:
  - name: Grasp
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +2 Stress
    range: Engaged
    damage_bonus: 2
    damage_type: Stress
  - name: Inject
    roll: d20 + 2
    attack_modifier: 2
    on_hit: Advance assimilation instead of damage
    range: Engaged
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
  - heading: Follow the signal · Passive.
    text: Gain +2 Competence to locate an infected subject through an active nanoprobe
      signal. Shielding or severing the signal removes this benefit.
    section: Passive abilities
    activation: passive
  - heading: Inject · Action.
    text: Use the assimilation attack above against one reachable susceptible target.
      Being Grappled does not make the injection automatic.
    section: Actions
    activation: action
  category: Standard
  health_basis: fixed
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  - rule.foundation-16-7-technological-adaptation
  - rule.foundation-16-8-borg-assimilation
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
  - kind: assimilation
    text: 'Only a listed injection attack introduces nanoprobes. Resolve an engaged
      attack against Defense. A hit injects instead of applying ordinary hit damage.
      An ordinary miss follows §3.1 and never injects. On injection mark one segment
      immediately, including on repeated exposure. Each victim tracks their own five
      segments. At the end of each affected turn save against Tenacity 6. Success
      delays progression. Failure adds one segment. Use the progression rules outside
      turn order.


      | Segment | What changes |

      |---|---|

      | 1 | A scan can detect nanoprobes. |

      | 2 | Apply Impaired 1. |

      | 3 | The victim hears the Collective. The player still decides how to respond.
      |

      | 4 | The Collective can issue compulsions. |

      | 5 | Full control. Stop progression saves. The player continues playing the
      PC under §16.8. |


      Ordinary recovery cannot clear assimilation. Establish what an intervention
      can accomplish before rolling. Tell the players when the next progression check
      occurs. At five segments rescue remains possible.'
    rule_ref: rule.foundation-16-8-borg-assimilation
    segments: 5
---

# Assimilation drone

*Standard · Borg · Collective · Assimilation*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Motivation.** Reach a susceptible target and inject nanoprobes.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.assimilation-drone::/stats/attacks/@name=Grasp/name}} | {{value:adversary.assimilation-drone::/stats/attacks/@name=Grasp/roll}} | {{value:adversary.assimilation-drone::/stats/attacks/@name=Grasp/on_hit}} | {{value:adversary.assimilation-drone::/stats/attacks/@name=Grasp/range}} |
| {{value:adversary.assimilation-drone::/stats/attacks/@name=Inject/name}} | {{value:adversary.assimilation-drone::/stats/attacks/@name=Inject/roll}} | {{value:adversary.assimilation-drone::/stats/attacks/@name=Inject/on_hit}} | {{value:adversary.assimilation-drone::/stats/attacks/@name=Inject/range}} |

#### Passive abilities

**Adaptive shielding · Shared Passive ([§16.7](ref:rule.foundation-16-7-technological-adaptation)).** Connected drones share progress against each Energy configuration. The first configuration takes three damaging Actions to defeat, the next two, then one per new modulation. Resolve the whole Action first. Even an ordinary miss counts if it deals damage. A fully mitigated injury contributes nothing. Once adapted, ignore that configuration’s damage including misses. Changing targets does not reset progress. Remodulation, interference with the link and Projectile or ordinary melee weapons give the crew distinct options. <!-- owned:b-3160d7f1dfe63c -->

**{{value:adversary.assimilation-drone::/stats/abilities/@heading=Follow%20the%20signal%20%C2%B7%20Passive./heading}}** {{value:adversary.assimilation-drone::/stats/abilities/@heading=Follow%20the%20signal%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.assimilation-drone::/stats/abilities/@heading=Inject%20%C2%B7%20Action./heading}}** {{value:adversary.assimilation-drone::/stats/abilities/@heading=Inject%20%C2%B7%20Action./text}}

#### Afflictions

**Assimilation · Personal clock ([§16.8](ref:rule.foundation-16-8-borg-assimilation)).** Only a listed injection attack introduces nanoprobes. Resolve an engaged attack against Defense. A hit injects instead of applying ordinary hit damage. An ordinary miss follows §3.1 and never injects. On injection mark one segment immediately, including on repeated exposure. Each victim tracks their own five segments. At the end of each affected turn save against Tenacity 6. Success delays progression. Failure adds one segment. Use the progression rules outside turn order. <!-- owned:b-e73081f658223f -->

| Segment | What changes |
|---|---|
| 1 | A scan can detect nanoprobes. |
| 2 | Apply Impaired 1. |
{{block:reference.bestiary-borg-personnel::row-5cda5ebb1adabe}}
| 4 | The Collective can issue compulsions. |
{{block:reference.bestiary-borg-personnel::row-ad718add7026c9}}

Ordinary recovery cannot clear assimilation. Establish what an intervention can accomplish before rolling. Tell the players when the next progression check occurs. At five segments rescue remains possible. <!-- owned:b-1b614eb4a0c21a -->

#### GM guidance

Acquire a subject. Show the injection tubules before the drone closes to contact.
