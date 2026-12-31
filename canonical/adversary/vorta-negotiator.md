---
id: adversary.vorta-negotiator
type: adversary
title: Vorta negotiator
summary: "A Dominion diplomat who evaluates concessions and offers controlled inspections without revealing the full mandate."
source: Personal Bestiary / Dominion personnel
audience: gm
glossary: false
stats:
  keywords:
  - Elite
  - Vorta
  - Dominion
  - Diplomacy
  defense: 10
  health: 9
  major: 18
  severe: 24
  competence: 4
  save: d8
  attacks:
  - name: Unarmed
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +0 Stress
    range: Engaged
    damage_bonus: 0
    damage_type: Stress
    equipment_ref: weapon.unarmed
  - name: Social pressure
    roll: d20 + 4
    attack_modifier: 4
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Treaty practice · Passive.
    text: Gain +2 Competence to identify an enforceable concession or a conflict between
      agreements. Use normal social attacks when pressing a demand.
    section: Passive abilities
    activation: passive
  - heading: Offer inspection · Action.
    text: Provide access to one verifiable record or site under the negotiator’s control.
      Specify its limits. Let the PCs inspect it before deciding whether to accept
      the offer.
    section: Actions
    activation: action
  - heading: Second audience · 1 Threat.
    text: When a promise could affect an absent party, open a channel to a reachable
      representative. The representative may reject the Vorta’s premise. Keep all
      earned Interest and previously accepted terms.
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
---

# Vorta negotiator

*Elite · Vorta · Dominion · Diplomacy*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 10 | 9 | 18 | 24 | +4 | d8 |

**Motivation.** Secure a concession without disclosing the full mandate.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.vorta-negotiator::/stats/attacks/@name=Unarmed/name}} | {{value:adversary.vorta-negotiator::/stats/attacks/@name=Unarmed/roll}} | {{value:adversary.vorta-negotiator::/stats/attacks/@name=Unarmed/on_hit}} | {{value:adversary.vorta-negotiator::/stats/attacks/@name=Unarmed/range}} |
| {{value:adversary.vorta-negotiator::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.vorta-negotiator::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.vorta-negotiator::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.vorta-negotiator::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.vorta-negotiator::/stats/abilities/@heading=Treaty%20practice%20%C2%B7%20Passive./heading}}** {{value:adversary.vorta-negotiator::/stats/abilities/@heading=Treaty%20practice%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.vorta-negotiator::/stats/abilities/@heading=Offer%20inspection%20%C2%B7%20Action./heading}}** {{value:adversary.vorta-negotiator::/stats/abilities/@heading=Offer%20inspection%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.vorta-negotiator::/stats/abilities/@heading=Second%20audience%20%C2%B7%201%20Threat./heading}}** {{value:adversary.vorta-negotiator::/stats/abilities/@heading=Second%20audience%20%C2%B7%201%20Threat./text}}

#### GM guidance

Decide which inspection site the negotiator can afford to lose. Let the PCs discover who chose the site before they commit.
