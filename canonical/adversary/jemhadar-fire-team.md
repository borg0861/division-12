---
id: adversary.jemhadar-fire-team
type: adversary
title: Jem’Hadar fire team
summary: "A Jem’Hadar squad that can prepare a shrouded position and deny passage with coordinated fire."
source: Personal Bestiary / Dominion personnel
audience: gm
glossary: false
stats:
  keywords:
  - Minion
  - Jem’Hadar
  - Dominion
  - Infantry
  defense: 8
  health: 2
  major: 15
  severe: 21
  competence: 0
  save: d4
  attacks:
  - name: Jem’Hadar plasma rifle
    roll: d20
    attack_modifier: 0
    on_hit: +12 Wound
    range: 3 zones
    damage_bonus: 12
    damage_type: Wound
    equipment_ref: weapon.jemhadar-plasma-rifle
  - name: Social pressure
    roll: d20
    attack_modifier: 0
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
  - heading: Concealed position · Passive.
    text: The team can begin shrouded if it had time and opportunity to prepare. Firing
      reveals the shooters’ position. Apply the ordinary cover rules to any actual
      protection that remains.
    section: Passive abilities
    activation: passive
  health_basis: per_member
  category: Minion
  rule_refs:
  - rule.foundation-14-1-competence
  - rule.foundation-14-2-categories-and-baselines
  - rule.foundation-14-5-abilities
  - rule.foundation-14-3-minion-squads-and-squadrons
  equipment_text: Jem’Hadar plasma rifle (Energy, Two-handed), medium armor when issued
    (19/25 against protected hits, already adjusted).
  equipment_refs:
  - armor.medium-armor
  - weapon.jemhadar-plasma-rifle
---

# Jem’Hadar fire team

*Minion · Jem’Hadar · Dominion · Infantry*

| Defense | Health | Major | Severe | Competence | Save |
|---:|---|---:|---:|---:|---|
| 8 | 2 each | 15 | 21 | +0 | d4 |

**Equipment.** Jem’Hadar plasma rifle (Energy, Two-handed), medium armor when issued (19/25 against protected hits, already adjusted).

**Motivation.** Keep the opposing team from crossing.

{{block:adversary.borg-maintenance-detail::b-fcc713b1cdcd59}}

#### Attacks

| Attack | Roll | On a hit | Range |
|---|---|---|---|
| {{value:adversary.jemhadar-fire-team::/stats/attacks/@name=Jem%E2%80%99Hadar%20plasma%20rifle/name}} | {{value:adversary.jemhadar-fire-team::/stats/attacks/@name=Jem%E2%80%99Hadar%20plasma%20rifle/roll}} | {{value:adversary.jemhadar-fire-team::/stats/attacks/@name=Jem%E2%80%99Hadar%20plasma%20rifle/on_hit}} | {{value:adversary.jemhadar-fire-team::/stats/attacks/@name=Jem%E2%80%99Hadar%20plasma%20rifle/range}} |
| {{value:adversary.jemhadar-fire-team::/stats/attacks/@name=Social%20pressure/name}} | {{value:adversary.jemhadar-fire-team::/stats/attacks/@name=Social%20pressure/roll}} | {{value:adversary.jemhadar-fire-team::/stats/attacks/@name=Social%20pressure/on_hit}} | {{value:adversary.jemhadar-fire-team::/stats/attacks/@name=Social%20pressure/range}} |

#### Passive abilities

**{{value:adversary.jemhadar-fire-team::/stats/abilities/@heading=Shrouding./heading}}** {{value:adversary.jemhadar-fire-team::/stats/abilities/@heading=Shrouding./text}}

**{{value:adversary.jemhadar-fire-team::/stats/abilities/@heading=Concealed%20position%20%C2%B7%20Passive./heading}}** {{value:adversary.jemhadar-fire-team::/stats/abilities/@heading=Concealed%20position%20%C2%B7%20Passive./text}}

#### GM guidance

Three soldiers start with 6 pooled Health. After losing 3 Health they can attack at most two distinct PCs on one shared roll. A third PC may cross while both are committed elsewhere.
