---
id: starframe.athena
type: starframe
title: Athena
summary: Huge vessel; Hull 22, Shields 16.
source: Starframe Catalog / Reference craft
audience: both
glossary: false
stats:
  size: Huge
  hull: 22
  armor: 0
  shields: 16
  thresholds: 20 / 25
  hero_defense: 12
  capacity: 36 / 36
  npc_defense: 9
  installations:
  - system: Phasers
    rating: d6
  - system: Launchers
    rating: d6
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
    rating: d10
  - system: Integrated Hologram Emitters
    rating: d6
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
    - Profile
    - Integrated
    - Saucer
    - Campus body
    rows:
    - - Size
      - Huge
      - Medium
      - Large
    - - Power
      - d10
      - d8
      - d10
    - - Maneuverability
      - d6
      - d8
      - d6
    - - Structural Integrity
      - d10
      - d8
      - d10
    - - Sensors
      - d10
      - d8
      - d10
    - - Computing
      - d12
      - d10
      - d12
    - - Resilience
      - d12
      - d8
      - d10
    - - Hull
      - '22'
      - '8'
      - '14'
    - - Shields
      - '16'
      - '6'
      - '10'
    - - Major / Severe
      - 20 / 25
      - 15 / 20
      - 17 / 22
    - - PC Defense before station benefits
      - '12'
      - '14'
      - '12'
    - - Phaser groups
      - '3'
      - '2'
      - '1'
    - - Launcher groups
      - '3'
      - '1'
      - '2'
  - columns:
    - Facility
    - Saucer
    - Campus body
    rows:
    - - Medical
      - d6
      - d10
    - - Scientific
      - d6
      - d12
    - - Engineering
      - d4
      - d8
    - - Diplomatic
      - —
      - d6
    - - Shuttlebay
      - —
      - d10
    - - Integrated Hologram Emitters
      - d6
      - d6
  attributes:
    Power: d10
    Maneuverability: d6
    Structural Integrity: d10
    Sensors: d10
    Computing: d12
    Resilience: d12
  section_stations:
    Saucer: &id001
    - Helm
    - Tactical
    - Engineering
    - Science
    - Command
    - Operations/Communications
    - Medical
    Campus body: *id001
---
# Athena

The USS Athena is both a starship and a campus for Starfleet cadets in the 32nd century. Its profile supports field instruction, research, and evacuation, with a separable saucer and campus body. Using this vessel in an earlier era requires the established time-displacement premise.

## Academy class · USS Athena


**32nd century · Huge.** The [Academy campus](https://www.startrek.com/StarfleetAcademy/campus-life) can take a class into deep space or send the saucer on a field assignment while the main body remains in San Francisco. Use a time-displacement premise for a TNG film-era appearance. The [production design](https://leefitzgerald.artstation.com/projects/vbGvZx) and [screen comparison](https://www.ex-astris-scientia.org/schematics/discovery_federation2.htm) inform the layout. The campus footprint and orbital shots suggest different sizes. Use Huge for the combined ship, with a Galaxy-scale facility budget. Ratings and firing groups are game allocations.

| Profile | Integrated | Saucer | Campus body |
|---|---|---|---|
| Size | Huge | Medium | Large |
| Power | d10 | d8 | d10 |
| Maneuverability | d6 | d8 | d6 |
| Structural Integrity | d10 | d8 | d10 |
| Sensors | d10 | d8 | d10 |
| Computing | d12 | d10 | d12 |
| Resilience | d12 | d8 | d10 |
| Hull | 22 | 8 | 14 |
| Shields | 16 | 6 | 10 |
| Major / Severe | 20 / 25 | 15 / 20 | 17 / 22 |
| PC Defense before station benefits | 12 | 14 | 12 |
| Phaser groups | 3 | 2 | 1 |
| Launcher groups | 3 | 1 | 2 |

**Starframe traits.** Independent Sections d6 and Planetary Landing Systems d4. The saucer has auxiliary warp propulsion. The detached main nacelles remain in orbit during landing. Record them with the campus body as propulsion equipment. They grant no independent activation or third damage track. The landed campus needs its main drive reconnected before it can undertake a conventional warp voyage.

**Installed systems.** Phasers d6, launchers d6, Enhanced Shields d8, Medical d10, Scientific d12, Engineering d8, Diplomatic d6, Shuttlebay d10 and Integrated Hologram Emitters d6 use 36/36 steps. Use the standard phaser and torpedo damage profiles. A visually dense torpedo barrage still consumes only the firing groups committed to it.

**Sections and crew.** The main bridge departs with the saucer. Give both sections distinct Helm, Tactical, Command, Science, Engineering, Operations/Communications and Medical stations. Place the atrium, main teaching facilities and shuttlebay in the campus body. Record everyone’s location before separation. Apply station benefits locally. Cadets can perform routine assignments and follow standing orders under §14.1. Enrolment alone grants no station benefit.

| Facility | Saucer | Campus body |
|---|---|---|
| Medical | d6 | d10 |
| Scientific | d6 | d12 |
| Engineering | d4 | d8 |
| Diplomatic | — | d6 |
| Shuttlebay | — | d10 |
| Integrated Hologram Emitters | d6 | d6 |

Local facility ratings use the existing installations. Track damage and spent weapons by section even while integrated. Apply the single joined failure clock and independent separated clocks under §7. Stabilize any section with an active failure clock before reintegration.

**NPC · Elite.** One shared turn, d20 + 4. Veteran Crew (emergency evacuation) adds +2 Competence to evacuations. Emergency Repairs restores 4 Shields or 2 Hull to the acting section when separated. Emergency Power (1 Threat) immediately restores 2 Shields to one vessel. Use the saucer to draw danger away from an evacuation. Once separated, choose which section acts each turn. The other continues routine work without a free attack.
