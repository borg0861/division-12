---
id: adversary.border-commander
type: adversary
title: Border commander
summary: "A Cardassian commander who establishes jurisdiction, redirects patrols, and seeks a defensible resolution without endangering ships."
source: Personal Bestiary / Cardassian personnel
audience: gm
glossary: false
stats:
  keywords:
  - Solo
  - Cardassian
  - Cardassian Union
  - Military
  - Command
  defense: 11
  health: 5
  major: 20
  severe: 25
  competence: 6
  save: d10
  attacks:
  - name: Cardassian phase-disruptor pistol
    roll: d20 + 6
    attack_modifier: 6
    on_hit: +10 Wound
    range: 2 zones
    damage_bonus: 10
    damage_type: Wound
    equipment_ref: weapon.cardassian-phase-disruptor-pistol
  - name: Social pressure
    roll: d20 + 6
    attack_modifier: 6
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Rules of engagement · Passive.
    text: Gain +2 Competence to establish jurisdiction or identify who can countermand
      an order.
    section: Passive abilities
    activation: passive
  - heading: Redirect the patrol · Action.
    text: Change one attached detail’s standing orders. Remove any benefit that depended
      on its old assignment once it leaves. The detail gains no extra attack.
    section: Actions
    activation: action
  - heading: Open conference · 1 Threat.
    text: When a private promise conflicts with a public order, invite one reachable
      authority into the discussion. The players decide what to disclose. A new audience
      may make the commander’s own position untenable.
    section: Threat abilities
    activation: threat
    threat_cost: 1
  - heading: Offer safe passage · 2 Threat.
    text: When a willing third party is in immediate danger, commit an available escort
      to extract them. Name the route and the protection the escort must abandon.
      The PCs can accompany the transfer, contest it or propose a safer route.
      The escort cannot move a PC or an unwilling witness by fiat.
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
  equipment_text: Cardassian phase-disruptor pistol (Energy).
  equipment_refs:
  - weapon.cardassian-phase-disruptor-pistol
---

# Border commander

*Solo · Cardassian · Cardassian Union · Military · Command*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 11 | 5 per PC | 20 | 25 | +6 | d10 |

**Equipment.** Cardassian phase-disruptor pistol (Energy).

**Motivation.** Bring every ship home and justify each order.

**Turns.** Half the participating PC count, rounded up, minimum two full turns per round. Alternate normally and save after each activation. <!-- owned:b-09646c19cb1468 -->

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.border-commander::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/name}} | {{value:adversary.border-commander::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/roll}} | {{value:adversary.border-commander::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/on_hit}} | {{value:adversary.border-commander::/stats/attacks/@name=Cardassian%20phase-disruptor%20pistol/range}} |
| {{value:adversary.border-commander::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.border-commander::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.border-commander::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.border-commander::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.border-commander::/stats/abilities/@heading=Rules%20of%20engagement%20%C2%B7%20Passive./heading}}** {{value:adversary.border-commander::/stats/abilities/@heading=Rules%20of%20engagement%20%C2%B7%20Passive./text}}

#### Actions

**{{value:adversary.border-commander::/stats/abilities/@heading=Redirect%20the%20patrol%20%C2%B7%20Action./heading}}** {{value:adversary.border-commander::/stats/abilities/@heading=Redirect%20the%20patrol%20%C2%B7%20Action./text}}

#### Threat abilities

**{{value:adversary.border-commander::/stats/abilities/@heading=Open%20conference%20%C2%B7%201%20Threat./heading}}** {{value:adversary.border-commander::/stats/abilities/@heading=Open%20conference%20%C2%B7%201%20Threat./text}}

**{{value:adversary.border-commander::/stats/abilities/@heading=Offer%20safe%20passage%20%C2%B7%202%20Threat./heading}}** {{value:adversary.border-commander::/stats/abilities/@heading=Offer%20safe%20passage%20%C2%B7%202%20Threat./text}}

#### GM guidance

Use this Solo when the commander can pursue several lines of action. The commander wants every ship home and a defensible explanation for each order issued. A neutral handoff may achieve both.

Personal turns grant no extra turns to an independently operated ship.
