---
id: reference.bestiary-borg-personnel
type: reference
title: Field Guide — Borg personnel
summary: "Select drones, a maintenance detail, or a Collective representative, and track shared Energy adaptation and individual assimilation separately."
source: Personal Bestiary · Borg personnel
audience: both
glossary: false
---

# Field Guide — Borg personnel

Decide what the Collective is trying to acquire, what will draw its attention and which drones are connected. A drone carrying a component may ignore the PCs until someone blocks its route. Reveal the assigned task through behavior.

| Profile | Category | Defense | Roll | Major / Severe | Health | Save | Damage on a hit |
|---|---|---:|---|---|---:|---|---|
| Maintenance detail | {{value:adversary.borg-maintenance-detail::/stats/category}} | {{value:adversary.borg-maintenance-detail::/stats/defense}} | {{value:adversary.borg-maintenance-detail::/stats/competence::d20}} | {{value:adversary.borg-maintenance-detail::/stats::major-severe}} | {{value:adversary.borg-maintenance-detail::/stats::health-basis}} | {{value:adversary.borg-maintenance-detail::/stats/save}} | {{value:adversary.borg-maintenance-detail::/stats/attacks/@name=Tool%20arm/name}} {{value:adversary.borg-maintenance-detail::/stats/attacks/@name=Tool%20arm/on_hit}} |
| Tactical drone | {{value:adversary.tactical-drone::/stats/category}} | {{value:adversary.tactical-drone::/stats/defense}} | {{value:adversary.tactical-drone::/stats/competence::d20}} | {{value:adversary.tactical-drone::/stats::major-severe}} | {{value:adversary.tactical-drone::/stats::health-basis}} | {{value:adversary.tactical-drone::/stats/save}} | {{value:adversary.tactical-drone::/stats/attacks/@name=Reinforced%20arm/name}} {{value:adversary.tactical-drone::/stats/attacks/@name=Reinforced%20arm/on_hit}} |
| Assimilation drone | {{value:adversary.assimilation-drone::/stats/category}} | {{value:adversary.assimilation-drone::/stats/defense}} | {{value:adversary.assimilation-drone::/stats/competence::d20}} | {{value:adversary.assimilation-drone::/stats::major-severe}} | {{value:adversary.assimilation-drone::/stats::health-basis}} | {{value:adversary.assimilation-drone::/stats/save}} | {{value:adversary.assimilation-drone::/stats/attacks/@name=Grasp/name}} {{value:adversary.assimilation-drone::/stats/attacks/@name=Grasp/on_hit}} |
| Vinculum custodian | {{value:adversary.vinculum-custodian::/stats/category}} | {{value:adversary.vinculum-custodian::/stats/defense}} | {{value:adversary.vinculum-custodian::/stats/competence::d20}} | {{value:adversary.vinculum-custodian::/stats::major-severe}} | {{value:adversary.vinculum-custodian::/stats::health-basis}} | {{value:adversary.vinculum-custodian::/stats/save}} | {{value:adversary.vinculum-custodian::/stats/attacks/@name=Tool%20arm/name}} {{value:adversary.vinculum-custodian::/stats/attacks/@name=Tool%20arm/on_hit}} |
| Collective representative | {{value:adversary.collective-representative::/stats/category}} | {{value:adversary.collective-representative::/stats/defense}} | {{value:adversary.collective-representative::/stats/competence::d20}} | {{value:adversary.collective-representative::/stats::major-severe}} | {{value:adversary.collective-representative::/stats::health-basis}} | {{value:adversary.collective-representative::/stats/save}} | {{value:adversary.collective-representative::/stats/attacks/@name=Reinforced%20arm/name}} {{value:adversary.collective-representative::/stats/attacks/@name=Reinforced%20arm/on_hit}} |

**Adaptive shielding · Shared Passive (§16.7).** Connected drones share progress against each Energy configuration. The first configuration takes three damaging Actions to defeat, the next two, then one per new modulation. Resolve the whole Action first. Even an ordinary miss counts if it deals damage. A fully mitigated injury contributes nothing. Once adapted, ignore that configuration’s damage including misses. Changing targets does not reset progress. Remodulation, interference with the link and Projectile or ordinary melee weapons give the crew distinct options.

**Assimilation · Personal clock (§16.8).** Only a listed injection attack introduces nanoprobes. Resolve an engaged attack against Defense. A hit injects instead of applying ordinary hit damage. An ordinary miss follows §3.1 and never injects. On injection mark one segment immediately, including on repeated exposure. Each victim tracks their own five segments. At the end of each affected turn, save against Tenacity 6. Success delays progression for that turn only; failure adds one segment. At five segments the Collective controls the victim and progression saves stop. Use the progression rules outside turn order. See [Borg assimilation](ref:rule.foundation-16-8-borg-assimilation) for intervention and recovery.

| Segment | What changes |
|---|---|
| 1 | A scan can detect nanoprobes. |
| 2 | Apply Impaired 1. |
| 3 | The victim hears the Collective. The player still decides how to respond. | <!-- owned:row-5cda5ebb1adabe -->
| 4 | The Collective can issue compulsions. |
| 5 | Full control. Stop progression saves. The player continues playing the PC under §16.8. | <!-- owned:row-ad718add7026c9 -->

{{block:adversary.assimilation-drone::b-1b614eb4a0c21a}}
