---
id: starframe.galaxy-explorer
type: starframe
title: Galaxy explorer
summary: Huge vessel; Hull 20, Shields 12.
source: Starframe Catalog / Reference craft
audience: both
glossary: false
stats:
  size: Huge
  hull: 20
  armor: 0
  shields: 12
  thresholds: 20 / 25
  hero_defense: 12
  capacity: 36 / 36
  npc_defense: 9
  installations:
  - system: Phaser arrays
    rating: d12
  - system: Launchers
    rating: d4
  - system: Enhanced Shields
    rating: d8
  - system: Medical
    rating: d10
  - system: Scientific
    rating: d12
  - system: Engineering
    rating: d8
  - system: Diplomatic
    rating: d6
  - system: Shuttlebay
    rating: d12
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
  section_allocations:
  - columns:
    - Statistic
    - Saucer
    - Stardrive
    - Integrated
    rows:
    - - Hull
      - '12'
      - '8'
      - '20'
    - - Shields
      - '6'
      - '6'
      - '12'
    - - Phaser systems
      - '3'
      - '3'
      - '6'
    - - Launcher systems
      - '1'
      - '1'
      - '2'
    - - Major / Severe
      - 17 / 22
      - 15 / 20
      - 20 / 25
    - - PC Defense before station benefits
      - '12'
      - '14'
      - '12'
  - columns:
    - Attribute
    - Saucer
    - Stardrive
    - Integrated
    rows:
    - - Power
      - d6
      - d8
      - d8
    - - Maneuverability
      - d6
      - d8
      - d6
    - - Structural Integrity
      - d6
      - d8
      - d8
    - - Sensors
      - d8
      - d10
      - d10
    - - Computing
      - d8
      - d6
      - d8
    - - Resilience
      - d6
      - d6
      - d8
  - columns:
    - Facility
    - Saucer
    - Stardrive
    - Integrated
    rows:
    - - Medical
      - d10
      - d4
      - d10
    - - Scientific
      - d10
      - d6
      - d12
    - - Engineering
      - d4
      - d8
      - d8
    - - Diplomatic
      - d6
      - —
      - d6
    - - Shuttlebay
      - d10
      - d6
      - d12
  attributes:
    Power: d8
    Maneuverability: d6
    Structural Integrity: d8
    Sensors: d10
    Computing: d8
    Resilience: d8
  section_stations:
    Saucer: &id001
    - Helm
    - Tactical
    - Engineering
    - Science
    - Command
    - Operations/Communications
    - Medical
    Stardrive: *id001
---
# Galaxy explorer

The Galaxy class combines deep-space exploration with diplomacy, research, and extensive accommodations. The Enterprise-D served as a home to families as well as Starfleet personnel. The catalog distinguishes exploration and wartime configurations and allocates existing systems between its separable sections.

**Galaxy.** Use Explorer. Twelve physical Type X arrays form six firing systems (d12). Two launchers (d4) operate while integrated. After separation each section has one usable launcher system. The saucer’s third physical launcher takes over one of the two firing allocations. Install Enhanced Shields d8, Medical d10, Scientific d12, Engineering d8, Diplomatic d6 and Shuttlebay d12. Include Independent Sections d6 and Civilian Population d4 for exploration. Omit the Complication on dedicated wartime configurations. Provide all seven stations with appropriate duplicates on the battle bridge and in departmental facilities. See the section table below.

## Galaxy configurations and separation


**Exploration** includes Civilian Population d4. **Wartime** omits it. Both use one 36-step installation budget. The sections divide existing resources and share any veteran capacity increase.

| Statistic | Saucer | Stardrive | Integrated |
|---|---:|---:|---:|
| Hull | 12 | 8 | 20 |
| Shields | 6 | 6 | 12 |
| Phaser systems | 3 | 3 | 6 |
| Launcher systems | 1 | 1 | 2 |
| Major / Severe | 17 / 22 | 15 / 20 | 20 / 25 |
| PC Defense before station benefits | 12 | 14 | 12 |

**Saucer.** Primary bridge, medical and counseling facilities, diplomatic facilities, primary scientific laboratories, main shuttlebay, civilian accommodations where applicable and impulse propulsion.

**Stardrive.** Battle bridge, main engineering, warp propulsion, secondary science facilities, auxiliary shuttlebays and primary tactical infrastructure.

Track losses and disabled systems by section while integrated. Use one catastrophic failure clock while joined. Apply the independent section rules in Foundations §7 when separating or rejoining. A launcher allocation already fired remains spent for the round, including when the saucer switches to its own launcher.

### Galaxy section profiles

| Attribute | Saucer | Stardrive | Integrated |
|---|---|---|---|
| Power | d6 | d8 | d8 |
| Maneuverability | d6 | d8 | d6 |
| Structural Integrity | d6 | d8 | d8 |
| Sensors | d8 | d10 | d10 |
| Computing | d8 | d6 | d8 |
| Resilience | d6 | d6 | d8 |

Use the allocated Hull and Shields above even when the section Attributes would give a different result. Changing configuration preserves every mark of damage.

| Facility | Saucer | Stardrive | Integrated |
|---|---|---|---|
| Medical | d10 | d4 | d10 |
| Scientific | d10 | d6 | d12 |
| Engineering | d4 | d8 | d8 |
| Diplomatic | d6 | — | d6 |
| Shuttlebay | d10 | d6 | d12 |

Use the column for the current configuration. These local capabilities draw on existing installations. They require no additional purchases or capacity. Each section has distinct Helm, Tactical, Command, Operations/Communications, Engineering, Science and Medical stations. Apply station benefits only where a qualified PC is operating the station.

**NPC turns.** Both sections share the vessel’s remaining turns. A Solo with three turns available could allocate two to the stardrive and one to the saucer. Each section tracks its own movement and available firing systems. Use the Defense and weapons rows in the NPC quick reference.


The [Galaxy technical reference](https://www.ditl.org/article-page.php?ArticleID=10) describes twelve physical arrays. Their grouping into six firing systems and the split above are game allocations.



## NPC options for the reference craft


{{block:starframe.defiant-escort::b-2b7fbf3509ea38}}

| Vessel | Crew and Defense | Passive | Action | Threat option | Tactical priority |
|---|---|---|---|---|---|
{{block:reference.starframe-catalog-guide::row-f9e8ee9edb2e1d}}
{{block:reference.starframe-catalog-guide::row-4e27306214622f}}
{{block:reference.starframe-catalog-guide::row-9d43a80e53a47d}}
{{block:reference.starframe-catalog-guide::row-d55b49fc84f457}}
{{block:reference.starframe-catalog-guide::row-e3503b2452362a}}
{{block:reference.starframe-catalog-guide::row-648a0e3a51caf4}}
{{block:reference.starframe-catalog-guide::row-9ffcc4cfa24c98}}

{{block:starframe.defiant-escort::b-d6e3a771326d2b}}
