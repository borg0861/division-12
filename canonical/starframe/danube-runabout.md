---
id: starframe.danube-runabout
type: starframe
title: Danube runabout
summary: Small vessel; Hull 12, Shields 6.
source: Starframe Catalog / Reference craft
audience: both
glossary: false
stats:
  size: Small
  hull: 12
  armor: 0
  shields: 6
  thresholds: 12 / 18
  hero_defense: 14
  capacity: 8 / 8
  npc_defense: 10
  installations:
  - system: Phaser arrays
    rating: d6
  - system: Launchers
    rating: d4
  stations:
  - Helm
  - Operations/Communications
  - Tactical
  configuration_notes: Choose one d6 mission installation; mission station where appropriate.
    Shield module raises Shields to 9.
  configurations:
  - name: Mission module
    choose_one_installation:
    - Scientific
    - Medical
    - Engineering
    - Enhanced System (long-range sensors)
    - Containment
    - Enhanced Shields
    rating: d6
    capacity_steps: 3
    conditional_overrides:
      Enhanced Shields:
        shields: 9
  attributes:
    Power: d6
    Maneuverability: d8
    Structural Integrity: d6
    Sensors: d8
    Computing: d6
    Resilience: d6
---

# Danube runabout

The Danube runabout bridges the gap between shuttlecraft and full starships. Its configurable mission installation lets a small crew undertake research, transport, rescue, or specialist assignments without committing a larger vessel.

Consult the Field Guide — Starships reference craft and configuration reminders for installed systems.


## Source configuration

**Danube.** Use d6 in all attributes except Maneuverability and Sensors, both d8. Group six physical phaser arrays into three systems (d6) and fit two launchers (d4). Modular Construction d6 designates the remaining three steps for mission equipment. Choose one d6 installation such as Scientific, Medical, Engineering, Enhanced System (long-range sensors), Containment or Enhanced Shields. The table assumes a non-shield module. Enhanced Shields raises Shields to 9. Provide Helm, Operations/Communications, Tactical and a mission station where appropriate.
