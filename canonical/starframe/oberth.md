---
id: starframe.oberth
type: starframe
title: Oberth
summary: Small vessel; Hull 10, Shields 5.
source: Starframe Catalog / Reference craft
audience: both
glossary: false
stats:
  size: Small
  hull: 10
  armor: 0
  shields: 5
  thresholds: 12 / 18
  hero_defense: 12
  capacity: 8 / 8
  npc_defense: 10
  attributes:
    Power: d4
    Maneuverability: d6
    Structural Integrity: d4
    Sensors: d8
    Computing: d6
    Resilience: d4
  installations:
  - system: Phaser systems
    rating: d4
  - system: Launchers
    rating: d2
  - system: Enhanced Shields
    rating: d2
  - system: Scientific
    rating: d8
  configurations:
  - name: 2370s survey refit
    attributes:
      Power: d2
    traits:
      Obsolete Architecture: d8
    limitations:
    - Legacy Systems
    - Aging Power Systems
    add_installations:
      Enhanced System (high-resolution sensors): d4
    capacity: 10/10
    veteran_milestones: 2
    remaining_refunded_ap: 14
---

# Oberth

The Oberth is a small research vessel represented by the USS Grissom of 2285. Its scientific role and modest installations suit close examination of unusual phenomena. The catalog also provides a later survey refit.

{{body:reference.starframe-context-ambassador}}
