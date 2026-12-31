---
id: adversary.jemhadar-sentry
type: adversary
title: Jem’Hadar sentry
summary: "A shrouding-capable Jem’Hadar guard whose plasma rifle can temporarily prevent Wound Recovery or equivalent physical repairs after a damaging hit."
source: Personal Bestiary / Dominion personnel
audience: gm
glossary: false
stats:
  keywords:
  - Standard
  - Jem’Hadar
  - Dominion
  - Security
  defense: 9
  health: 5
  major: 16
  severe: 22
  competence: 2
  save: d6
  attacks:
  - name: Jem’Hadar plasma rifle
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +12 Wound
    range: 3 zones
    damage_bonus: 12
    damage_type: Wound
    equipment_ref: weapon.jemhadar-plasma-rifle
  - name: Social pressure
    roll: d20 + 2
    attack_modifier: 2
    on_hit: +8 Stress before leverage
    range: Narrative
    damage_bonus: 8
    damage_type: Stress before leverage
  abilities:
  - heading: Shrouding.
    text: When a Jem’Hadar can shroud, conventional sight alone cannot locate the
      concealed individual. Give the crew a chance to notice disturbed dust, displaced
      water or another tell. Resolve detection only when uncertain. Use ordinary blind
      fire where appropriate. Determine surprise once for the encounter. Shrouding
      never grants another turn.
    section: Passive abilities
    activation: passive
  - heading: Watch the exit · Passive.
    text: Gain +2 Competence when tracking someone crossing the assigned perimeter.
    section: Passive abilities
    activation: passive
  - heading: Cellular disruption · 2 Threat.
    text: After the sentry’s plasma rifle hit deals damage, prevent Wound Recovery
      or equivalent physical repairs through the end of the target’s turn. Stress
      Recovery remains available. This adapts the weapon effect for NPC use. It requires
      no SP.
    section: Threat abilities
    activation: threat
    threat_cost: 2
  category: Standard
  health_basis: fixed
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  - rule.threat
  equipment_text: Jem’Hadar plasma rifle (Energy, Two-handed), medium armor when issued
    (20/26 against protected hits, already adjusted).
  equipment_refs:
  - armor.medium-armor
  - weapon.jemhadar-plasma-rifle
---

# Jem’Hadar sentry

*Standard · Jem’Hadar · Dominion · Security*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 9 | 5 | 16 | 22 | +2 | d6 |

**Equipment.** Jem’Hadar plasma rifle (Energy, Two-handed), medium armor when issued (20/26 against protected hits, already adjusted).

**Motivation.** Keep a prisoner alive and in custody.

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.jemhadar-sentry::/stats/attacks/@name=Jem%E2%80%99Hadar%20plasma%20rifle/name}} | {{value:adversary.jemhadar-sentry::/stats/attacks/@name=Jem%E2%80%99Hadar%20plasma%20rifle/roll}} | {{value:adversary.jemhadar-sentry::/stats/attacks/@name=Jem%E2%80%99Hadar%20plasma%20rifle/on_hit}} | {{value:adversary.jemhadar-sentry::/stats/attacks/@name=Jem%E2%80%99Hadar%20plasma%20rifle/range}} |
| {{value:adversary.jemhadar-sentry::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.jemhadar-sentry::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.jemhadar-sentry::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.jemhadar-sentry::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.jemhadar-sentry::/stats/abilities/@heading=Shrouding./heading}}** {{value:adversary.jemhadar-sentry::/stats/abilities/@heading=Shrouding./text}}

**{{value:adversary.jemhadar-sentry::/stats/abilities/@heading=Watch%20the%20exit%20%C2%B7%20Passive./heading}}** {{value:adversary.jemhadar-sentry::/stats/abilities/@heading=Watch%20the%20exit%20%C2%B7%20Passive./text}}

#### Threat abilities

**{{value:adversary.jemhadar-sentry::/stats/abilities/@heading=Cellular%20disruption%20%C2%B7%202%20Threat./heading}}** {{value:adversary.jemhadar-sentry::/stats/abilities/@heading=Cellular%20disruption%20%C2%B7%202%20Threat./text}}

#### GM guidance

A sentry ordered to deliver a prisoner alive has a reason to admit a medic under guard. The medic’s equipment may receive much closer scrutiny than their credentials.
