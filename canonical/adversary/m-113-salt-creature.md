---
id: adversary.m-113-salt-creature
type: adversary
title: M-113 salt creature
summary: "An intelligent mimic that requires salt to survive and can extract it from a susceptible victim in sustained contact."
source: Personal Bestiary / Additional wildlife and anomalous encounters
audience: gm
glossary: false
stats:
  keywords:
  - Elite
  - Anomalous encounters
  - Intelligent life
  - Mimicry
  defense: 10
  health: 9
  major: 18
  severe: 24
  competence: 4
  save: d8
  attacks:
  - name: Grasp
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +4 Stress
    range: Engaged
    damage_bonus: 4
    damage_type: Stress
  - name: Social pressure
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Familiar face · Passive.
    text: Different observers can perceive different familiar people. Give each observer
      a concrete identifying detail. Comparing accounts can expose the disagreement
      without a roll. An appearance supplies no private memories or access codes.
    section: Passive abilities
    activation: passive
  - heading: Salt extraction · Action.
    text: Against a susceptible target already held in sustained contact, make an
      engaged attack. On a hit apply the ordinary grasp damage and begin a three-segment
      deprivation clock. Each interval of continued extraction fills one segment and
      causes 1 Wound. Announce the interval before it begins. Once the clock fills,
      continued extraction inflicts 1 Wound each further interval. Breaking contact
      stops extraction immediately. Replenishing the lost salts under appropriate
      medical care clears the clock. Existing injuries require normal recovery.
    section: Actions
    activation: action
  - heading: Plea for help · 1 Threat.
    text: When someone recognizes the deception, let a reachable witness hear a plea
      in a familiar voice. The witness can respond according to their own judgment.
      Discovered contradictions remain true.
    section: Threat abilities
    activation: threat
    threat_cost: 1
  category: Elite
  health_basis: fixed
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  - rule.threat
  - rule.clocks
  exceptional_mechanics:
  - kind: deprivation
    text: Against a susceptible target already held in sustained contact, make an
      engaged attack. On a hit apply the ordinary grasp damage and begin a three-segment
      deprivation clock. Each interval of continued extraction fills one segment and
      causes 1 Wound. Announce the interval before it begins. Once the clock fills,
      continued extraction inflicts 1 Wound each further interval. Breaking contact
      stops extraction immediately. Replenishing the lost salts under appropriate
      medical care clears the clock. Existing injuries require normal recovery.
    rule_ref: rule.clocks
    segments: 3
---

# M-113 salt creature

*Elite · Anomalous encounters · Intelligent life · Mimicry*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 10 | 9 | 18 | 24 | +4 | d8 |

**Motivation.** Secure a continuing source of salt.

The lifeform encountered on M-113 could imitate familiar people and needed substantial quantities of salt to live. Its search for sustenance is what makes contact dangerous.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.m-113-salt-creature::/stats/attacks/@name=Grasp/name}} | {{value:adversary.m-113-salt-creature::/stats/attacks/@name=Grasp/roll}} | {{value:adversary.m-113-salt-creature::/stats/attacks/@name=Grasp/on_hit}} | {{value:adversary.m-113-salt-creature::/stats/attacks/@name=Grasp/range}} |
| {{value:adversary.m-113-salt-creature::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.m-113-salt-creature::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.m-113-salt-creature::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.m-113-salt-creature::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.m-113-salt-creature::/stats/abilities/@heading=Familiar%20face%20%C2%B7%20Passive./heading}}** {{value:adversary.m-113-salt-creature::/stats/abilities/@heading=Familiar%20face%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.m-113-salt-creature::/stats/abilities/@heading=Salt%20extraction%20%C2%B7%20Action./heading}}** {{value:adversary.m-113-salt-creature::/stats/abilities/@heading=Salt%20extraction%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.m-113-salt-creature::/stats/abilities/@heading=Plea%20for%20help%20%C2%B7%201%20Threat./heading}}** {{value:adversary.m-113-salt-creature::/stats/abilities/@heading=Plea%20for%20help%20%C2%B7%201%20Threat./text}}

#### GM guidance

A sample of a safe salt source gives the crew a way to test whether a continuing supply can replace predation.
