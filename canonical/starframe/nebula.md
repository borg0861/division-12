---
id: starframe.nebula
type: starframe
title: Nebula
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
  capacity: 35 / 36
  npc_defense: 9
  configurations:
  - name: Survey pod
    pod:
      Enhanced System (long-range sensors): d6
    capacity: 35/36
  - name: Tactical pod
    replace_installations:
      Launchers: d10
    remove_pod_effects:
    - Enhanced System (long-range sensors)
    pod_launcher_systems: 3
    capacity: 35/36
    remove_installations:
    - Mission pod (included)
  attributes:
    Power: d8
    Maneuverability: d6
    Structural Integrity: d8
    Sensors: d10
    Computing: d8
    Resilience: d8
  installations:
  - system: Phaser systems
    rating: d10
  - system: Launchers
    rating: d4
  - system: Enhanced Shields
    rating: d8
  - system: Medical
    rating: d8
  - system: Scientific
    rating: d10
  - system: Engineering
    rating: d8
  - system: Diplomatic
    rating: d6
  - system: Shuttlebay
    rating: d10
  - system: Mission pod (included)
    rating: d6
---

# Nebula

The Nebula is a configurable explorer whose dorsal mission pod allows different assignments on the same frame. The catalog provides survey and tactical alternatives without adding both sets of capabilities to one installation.

{{body:reference.starframe-context-ambassador}}
