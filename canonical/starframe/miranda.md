---
id: starframe.miranda
type: starframe
title: Miranda
summary: Medium vessel; Hull 14, Shields 7.
source: Starframe Catalog / Reference craft
audience: both
glossary: false
stats:
  size: Medium
  hull: 14
  armor: 0
  shields: 7
  thresholds: 15 / 20
  hero_defense: 14
  capacity: 15 / 16
  npc_defense: 11
  configurations:
  - name: 2370s patrol refit
    traits:
      Obsolete Architecture: d8
    limitations:
    - Legacy Systems
    - Outdated Sensors
    attributes:
      Sensors: d4
    replace_installations:
      Enhanced Shields: d6
      Engineering: d6
    shields: 9
    capacity: 18/18
    veteran_milestones: 2
    remaining_refunded_ap: 7
  attributes:
    Power: d6
    Maneuverability: d8
    Structural Integrity: d6
    Sensors: d6
    Computing: d6
    Resilience: d6
  installations:
  - system: Phaser systems
    rating: d6
  - system: Launchers
    rating: d4
  - system: Enhanced Shields
    rating: d2
  - system: Medical
    rating: d4
  - system: Scientific
    rating: d4
  - system: Engineering
    rating: d4
  - system: Shuttlebay
    rating: d6
---

# Miranda

The Miranda class serves as a versatile patrol cruiser, represented here by the roll-bar-equipped USS Reliant configuration. Individual ships may differ in fittings, and the catalog includes a later patrol refit rather than treating every Miranda as identical.

{{body:reference.starframe-context-ambassador}}
