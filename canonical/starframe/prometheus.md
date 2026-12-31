---
id: starframe.prometheus
type: starframe
title: Prometheus
summary: Large vessel; Hull 20, Shields 14.
source: Starframe Catalog / Reference craft
audience: both
glossary: false
stats:
  size: Large
  hull: 20
  armor: 3
  shields: 14
  thresholds: 17 / 22
  hero_defense: 14
  capacity: 29 / 29
  npc_defense: 10
  installations:
  - system: Phaser arrays
    rating: d12
  - system: Launchers
    rating: d6
  - system: Enhanced Shields
    rating: d8
  - system: Ablative Armor
    rating: d6
  - system: Integrated Hologram Emitters
    rating: d6
  - system: Medical
    rating: d6
  - system: Scientific
    rating: d4
  - system: Engineering
    rating: d6
  - system: Shuttlebay
    rating: d4
  stations:
  - Helm
  - Tactical
  - Engineering
  - Science
  - Command
  - Operations/Communications
  - Medical
  configuration_notes: Section facilities use existing installations without additional
    capacity; station benefits apply locally.
  attributes:
    Power: d10
    Maneuverability: d8
    Structural Integrity: d10
    Sensors: d8
    Computing: d10
    Resilience: d10
  section_allocations:
  - columns:
    - Profile
    - Integrated
    - Alpha · saucer
    - Beta · upper drive
    - Gamma · lower drive
    rows:
    - - Size
      - Large
      - Medium
      - Small
      - Small
    - - Power
      - d10
      - d8
      - d10
      - d10
    - - Maneuverability
      - d8
      - d8
      - d10
      - d10
    - - Structural Integrity
      - d10
      - d8
      - d6
      - d6
    - - Sensors
      - d8
      - d8
      - d6
      - d6
    - - Computing
      - d10
      - d10
      - d8
      - d8
    - - Resilience
      - d10
      - d8
      - d6
      - d6
    - - Hull
      - '20'
      - '8'
      - '6'
      - '6'
    - - Shields
      - '14'
      - '6'
      - '4'
      - '4'
    - - Ablative armor
      - '3'
      - '1'
      - '1'
      - '1'
    - - Major / Severe
      - 17 / 22
      - 15 / 20
      - 12 / 18
      - 12 / 18
    - - PC Defense
      - '14'
      - '14'
      - '16'
      - '16'
    - - Phaser systems
      - '6'
      - '2'
      - '2'
      - '2'
    - - Launchers
      - '3'
      - '1'
      - '1'
      - '1'
  - columns:
    - Facility
    - Alpha · saucer
    - Beta · upper drive
    - Gamma · lower drive
    rows:
    - - Medical
      - d6
      - —
      - —
    - - Scientific
      - d4
      - —
      - —
    - - Engineering
      - —
      - d6
      - —
    - - Shuttlebay
      - —
      - —
      - d4
    - - Integrated Hologram Emitters
      - d6
      - d6
      - d6
  section_stations:
    Alpha · saucer:
    - Helm
    - Tactical
    - Operations/Communications
    - Command
    - Science
    - Medical
    Beta · upper drive:
    - Helm
    - Tactical
    - Operations/Communications
    - Engineering
    Gamma · lower drive:
    - Helm
    - Tactical
    - Operations/Communications
---
# Prometheus

The USS Prometheus is a late-24th-century tactical prototype capable of separating into three independently maneuvering sections. Its multi-vector configuration and distributed holographic coverage distinguish it from other cruisers. Use the established allocation of weapons, facilities, and turns across its linked sections.

## Prometheus class · Tactical cruiser


**Late 24th century · USS Prometheus.** The prototype in [Message in a Bottle](https://voy.trekcore.com/episodes/season4/4x14/synopsis.html) can split into three attack vectors. [DITL](https://www.ditl.org/ship-page.php?ClassID=fedprometheus) lists twelve arrays and two tubes. The [Starship Handbook](https://trek.escape-committee.co.uk/Starship%20Handbook.pdf#page=72) lists thirteen and three. This game profile uses six paired phaser systems and three launchers so each vector has the same weapons. Ratings, station locations and allocations are campaign choices.

| Profile | Integrated | Alpha · saucer | Beta · upper drive | Gamma · lower drive |
|---|---|---|---|---|
| Size | Large | Medium | Small | Small |
| Power | d10 | d8 | d10 | d10 |
| Maneuverability | d8 | d8 | d10 | d10 |
| Structural Integrity | d10 | d8 | d6 | d6 |
| Sensors | d8 | d8 | d6 | d6 |
| Computing | d10 | d10 | d8 | d8 |
| Resilience | d10 | d8 | d6 | d6 |
| Hull | 20 | 8 | 6 | 6 |
| Shields | 14 | 6 | 4 | 4 |
| Ablative armor | 3 | 1 | 1 | 1 |
| Major / Severe | 17 / 22 | 15 / 20 | 12 / 18 | 12 / 18 |
| PC Defense | 14 | 14 | 16 | 16 |
| Phaser systems | 6 | 2 | 2 | 2 |
| Launchers | 3 | 1 | 1 | 1 |

**Starframe traits.** Independent Sections d12, Advanced Automation d12, Multi-Vector Assault Mode d6 and Miniaturization d10. Apply the usual automation and restricted-access complications.

**Installed systems.** Large capacity 24 plus 5 from Miniaturization. Phaser arrays d12 and launchers d6 use 9 steps within the 6/4 limits. Enhanced Shields d8 and Ablative Armor d6 use 7. Integrated Hologram Emitters d6 cover all three sections for 3. Medical d6, Scientific d4, Engineering d6 and Shuttlebay d4 use 10. Total 29/29.

**Crew and facilities.** Each section has its own Helm, Tactical and Operations/Communications stations. Alpha adds Command, Science and Medical with the medical and scientific facilities. Beta has main Engineering and its d6 facility. Gamma carries the d4 bay. Facilities retain their ratings locally. Record each PC’s location before separating. A command link permits coordinated fire only. It does not extend station passives or move crew between sections.

**Damage and control.** Use Foundations §§7 and 19.5. Keep each section’s tracks and system damage while joined. One integrated failure clock becomes relevant at zero combined Hull. When separated, resolve failure locally and stabilize any affected section before rejoining. For a linked salvo use the directing section’s Power and measure range from each firing section. Mark fired weapons on their own sections. Losing the link leaves local controls intact.

**NPC · Solo.** Use d20 + 6. All sections share the original turn allowance. Use Veteran Crew (damage control) as the Passive and Precision Strike (2 Threat) on a hit to disable a system. For the Multi-Vector Assault Action, the acting section directs one ordinary salvo across linked sections using the same restrictions as the PC Asset. Fire from several positions to reach dispersed targets. Reserve systems for later turns when a target is likely to come into range.
