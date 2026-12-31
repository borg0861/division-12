---
id: adversary.horta
type: adversary
title: Horta
summary: "An intelligent, rock-tunneling lifeform defending its eggs; communication and the return of its young can resolve the encounter."
source: Personal Bestiary / Additional wildlife and anomalous encounters
audience: gm
glossary: false
stats:
  keywords:
  - Elite
  - Anomalous encounters
  - Intelligent life
  - First contact
  defense: 10
  health: 9
  major: 18
  severe: 24
  competence: 4
  save: d8
  attacks:
  - name: Corrosive touch
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +6 Wound
    range: Engaged
    damage_bonus: 6
    damage_type: Wound
  - name: Social pressure
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Tunnel · Passive.
    text: The Horta can make a path through suitable rock. The path remains for others
      to follow if it is safe and wide enough.
    section: Passive abilities
    activation: passive
  - heading: Write in stone · Action.
    text: Etch a symbol or short message into a surface. Repeated shapes can identify
      the missing eggs before the crew establishes fluent communication.
    section: Actions
    activation: action
  - heading: Seal the route · 2 Threat.
    text: With suitable loose material, collapse an unoccupied passage behind the
      Horta. Indicate the instability first. Leave a route the crew can excavate or
      negotiate to reopen.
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
---

# Horta

*Elite · Anomalous encounters · Intelligent life · First contact*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 10 | 9 | 18 | 24 | +4 | d8 |

**Motivation.** Recover the eggs and protect the nursery.

Horta are intelligent silicon-based lifeforms. The encounter on Janus VI established that their subterranean existence and unusual biology could make their young easy for miners to mistake for mineral deposits.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.horta::/stats/attacks/@name=Corrosive%20touch/name}} | {{value:adversary.horta::/stats/attacks/@name=Corrosive%20touch/roll}} | {{value:adversary.horta::/stats/attacks/@name=Corrosive%20touch/on_hit}} | {{value:adversary.horta::/stats/attacks/@name=Corrosive%20touch/range}} |
| {{value:adversary.horta::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.horta::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.horta::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.horta::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.horta::/stats/abilities/@heading=Tunnel%20%C2%B7%20Passive./heading}}** {{value:adversary.horta::/stats/abilities/@heading=Tunnel%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.horta::/stats/abilities/@heading=Write%20in%20stone%20%C2%B7%20Action./heading}}** {{value:adversary.horta::/stats/abilities/@heading=Write%20in%20stone%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.horta::/stats/abilities/@heading=Seal%20the%20route%20%C2%B7%202%20Threat./heading}}** {{value:adversary.horta::/stats/abilities/@heading=Seal%20the%20route%20%C2%B7%202%20Threat./text}}

#### GM guidance

Treat the Horta as an intelligent participant. A mining crew has carried away a chamber of eggs as mineral samples. Place a damaged sample and a perfectly smooth tunnel near the first encounter.

Returning the eggs and establishing safe excavation boundaries can resolve the encounter. Use social combat only when both parties understand what is being contested.
