---
id: adversary.collective-representative
type: adversary
title: Collective representative
summary: "A Borg speaker who directs local drones, negotiates concessions, and can attempt assimilation through direct contact."
source: Personal Bestiary / Borg personnel
audience: gm
glossary: false
stats:
  keywords:
  - Solo
  - Borg
  - Collective
  - Command
  - Assimilation
  defense: 11
  health: 5
  major: 20
  severe: 25
  competence: 6
  save: d10
  attacks:
  - name: Reinforced arm
    roll: d20 + 6
    attack_modifier: 6
    on_hit: +6 Wound
    range: Engaged
    damage_bonus: 6
    damage_type: Wound
  - name: Inject
    roll: d20 + 6
    attack_modifier: 6
    on_hit: Advance assimilation instead of damage
    range: Engaged
  - name: Social pressure
    roll: d20 + 6
    attack_modifier: 6
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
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
  - heading: Shared observations · Passive.
    text: The representative can act on what connected drones actually perceive. A
      severed team supplies no live updates.
    section: Passive abilities
    activation: passive
  - heading: Inject · Action.
    text: Use the same engaged attack as an assimilation drone.
    section: Actions
    activation: action
  - heading: State the bargain · Action.
    text: Demonstrate one fact learned through the link and demand a specific concession.
      Resolve one social attack where the stakes permit it. Social defeat alone cannot
      assimilate anyone.
    section: Actions
    activation: action
  - heading: Reroute the task · 2 Threat.
    text: When a route is blocked, reassign an available maintenance detail to an
      accessible alternate route. Show where it is headed. The detail abandons its
      previous work and gains no free activation.
    section: Threat abilities
    activation: threat
    threat_cost: 2
  health_basis: per_hero
  category: Solo
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  - rule.foundation-14-4-solos
  - rule.threat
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

# Collective representative

*Solo · Borg · Collective · Command · Assimilation*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 11 | 5 per PC | 20 | 25 | +6 | d10 |

**Motivation.** Obtain cooperation or acquire the subject.

{{block:adversary.border-commander::b-09646c19cb1468}}

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.collective-representative::/stats/attacks/@name=Reinforced%20arm/name}} | {{value:adversary.collective-representative::/stats/attacks/@name=Reinforced%20arm/roll}} | {{value:adversary.collective-representative::/stats/attacks/@name=Reinforced%20arm/on_hit}} | {{value:adversary.collective-representative::/stats/attacks/@name=Reinforced%20arm/range}} |
| {{value:adversary.collective-representative::/stats/attacks/@name=Inject/name}} | {{value:adversary.collective-representative::/stats/attacks/@name=Inject/roll}} | {{value:adversary.collective-representative::/stats/attacks/@name=Inject/on_hit}} | {{value:adversary.collective-representative::/stats/attacks/@name=Inject/range}} |
| {{value:adversary.collective-representative::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.collective-representative::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.collective-representative::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.collective-representative::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

{{block:adversary.assimilation-drone::b-3160d7f1dfe63c}}

**{{value:adversary.collective-representative::/stats/abilities/@heading=Shared%20observations%20%C2%B7%20Passive./heading}}** {{value:adversary.collective-representative::/stats/abilities/@heading=Shared%20observations%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.collective-representative::/stats/abilities/@heading=Inject%20%C2%B7%20Action./heading}}** {{value:adversary.collective-representative::/stats/abilities/@heading=Inject%20%C2%B7%20Action./text}}

**{{value:adversary.collective-representative::/stats/abilities/@heading=State%20the%20bargain%20%C2%B7%20Action./heading}}** {{value:adversary.collective-representative::/stats/abilities/@heading=State%20the%20bargain%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.collective-representative::/stats/abilities/@heading=Reroute%20the%20task%20%C2%B7%202%20Threat./heading}}** {{value:adversary.collective-representative::/stats/abilities/@heading=Reroute%20the%20task%20%C2%B7%202%20Threat./text}}

#### Afflictions

{{block:adversary.assimilation-drone::b-e73081f658223f}}

| Segment | What changes |
|---|---|
| 1 | A scan can detect nanoprobes. |
| 2 | Apply Impaired 1. |
{{block:reference.bestiary-borg-personnel::row-5cda5ebb1adabe}}
| 4 | The Collective can issue compulsions. |
{{block:reference.bestiary-borg-personnel::row-ad718add7026c9}}

{{block:adversary.assimilation-drone::b-1b614eb4a0c21a}}

#### GM guidance

Use this Solo for a confrontation in which a single voice directs the local Collective. Each turn gives the representative a personal Move and Action. Independent drones retain their own activations. The representative cannot spend a personal turn to fire a ship’s weapons.
