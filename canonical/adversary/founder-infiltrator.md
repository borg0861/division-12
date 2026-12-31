---
id: adversary.founder-infiltrator
type: adversary
title: Founder infiltrator
summary: "A Dominion shapeshifter who exploits borrowed authority and conflicting orders without acquiring the copied person’s credentials."
source: Personal Bestiary / Dominion personnel
audience: gm
glossary: false
stats:
  keywords:
  - Solo
  - Founder
  - Dominion
  - Infiltration
  - Shapeshifter
  defense: 11
  health: 5
  major: 20
  severe: 25
  competence: 6
  save: d10
  attacks:
  - name: Shaped limb
    roll: d20 + 6
    attack_modifier: 6
    on_hit: +6 Wound
    range: Engaged
    damage_bonus: 6
    damage_type: Wound
  - name: Social pressure
    roll: d20 + 6
    attack_modifier: 6
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Borrowed authority · Passive.
    text: Use the apparent office’s normal access where observers accept the identity.
      Require actual authentication at a secured console.
    section: Passive abilities
    activation: passive
  - heading: Assume a form · Action.
    text: Adopt a plausible observed appearance or reshape to pass through an accessible
      opening. Clothing and apparent insignia do not grant credentials, memories or
      the function of copied equipment. A witnessed transformation remains witnessed.
    section: Actions
    activation: action
  - heading: Flow free · 1 Threat.
    text: At the beginning of a turn, escape an ordinary physical restraint with a
      gap the infiltrator can flow through. A sealed container or functioning containment
      field still requires a way out.
    section: Threat abilities
    activation: threat
    threat_cost: 1
  - heading: Conflicting orders · 2 Threat.
    text: While an identity remains credible, transmit a plausible countermand to
      a reachable team that recognizes its authority. Announce the conflict before
      the team acts. Direct verification or evidence of impersonation can resolve
      it. A publicly exposed identity loses this option.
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
---

# Founder infiltrator

*Solo · Founder · Dominion · Infiltration · Shapeshifter*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 11 | 5 per PC | 20 | 25 | +6 | d10 |

**Motivation.** Use conflicting instructions to split the response.

{{block:adversary.border-commander::b-09646c19cb1468}}

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.founder-infiltrator::/stats/attacks/@name=Shaped%20limb/name}} | {{value:adversary.founder-infiltrator::/stats/attacks/@name=Shaped%20limb/roll}} | {{value:adversary.founder-infiltrator::/stats/attacks/@name=Shaped%20limb/on_hit}} | {{value:adversary.founder-infiltrator::/stats/attacks/@name=Shaped%20limb/range}} |
| {{value:adversary.founder-infiltrator::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.founder-infiltrator::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.founder-infiltrator::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.founder-infiltrator::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.founder-infiltrator::/stats/abilities/@heading=Borrowed%20authority%20%C2%B7%20Passive./heading}}** {{value:adversary.founder-infiltrator::/stats/abilities/@heading=Borrowed%20authority%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.founder-infiltrator::/stats/abilities/@heading=Assume%20a%20form%20%C2%B7%20Action./heading}}** {{value:adversary.founder-infiltrator::/stats/abilities/@heading=Assume%20a%20form%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.founder-infiltrator::/stats/abilities/@heading=Flow%20free%20%C2%B7%201%20Threat./heading}}** {{value:adversary.founder-infiltrator::/stats/abilities/@heading=Flow%20free%20%C2%B7%201%20Threat./text}}

**{{value:adversary.founder-infiltrator::/stats/abilities/@heading=Conflicting%20orders%20%C2%B7%202%20Threat./heading}}** {{value:adversary.founder-infiltrator::/stats/abilities/@heading=Conflicting%20orders%20%C2%B7%202%20Threat./text}}

#### GM guidance

Before play, identify the person replaced, two things the infiltrator learned and one development it missed. For four participating PCs use 20 Health and two full turns. Use [§14.4](ref:rule.foundation-14-4-solos) for other groups.
