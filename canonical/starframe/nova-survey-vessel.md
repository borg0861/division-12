---
id: starframe.nova-survey-vessel
type: starframe
title: Nova survey vessel
summary: Medium vessel; Hull 14, Shields 6.
source: Starframe Catalog / Reference craft
audience: both
glossary: false
stats:
  size: Medium
  hull: 14
  armor: 0
  shields: 6
  thresholds: 15 / 20
  hero_defense: 12
  capacity: 16 / 16
  npc_defense: 9
  installations:
  - system: Phaser arrays
    rating: d6
  - system: Torpedo launchers
    rating: d4
  - system: Scientific
    rating: d12
  - system: Medical
    rating: d4
  - system: Engineering
    rating: d2
  - system: Shuttlebay
    rating: d6
  stations:
  - Helm
  - Tactical
  - Engineering
  - Science
  - Command
  - Operations/Communications
  - Medical
  configuration_notes: Scientific d12 with Highly Specialized d2, or Scientific d10
    general survey.
  configurations:
  - name: General survey
    replace_installations:
      Scientific: d10
    remove_facility_complications:
    - Highly Specialized
    laboratory_capacity: 5
    laboratory_cost_ap: 35
  attributes:
    Power: d6
    Maneuverability: d6
    Structural Integrity: d6
    Sensors: d10
    Computing: d10
    Resilience: d6
  facility_complications:
  - system: Scientific
    trait: Highly Specialized
    rating: d2
---

# Nova survey vessel

The Nova is a dedicated scientific survey vessel, equipped for intensive investigations rather than extended general exploration. The catalog distinguishes a specialized research facility from the more versatile general-survey configuration.

## Nova class · Scientific survey vessel


**Late 24th century · Medium · USS Equinox.** Division 12 favors the Nova for short-range investigations. A team can bring a laboratory suited to the suspected phenomenon and still investigate other explanations when the first theory falls apart. The assignment alone says nothing about Special Collections clearance.

| Power | Maneuverability | Structural Integrity | Sensors | Computing | Resilience |
|---|---|---|---|---|---|
| d6 | d6 | d6 | d10 | d10 | d6 |

Hull 14, Shields 6, no armor. Major 15, Severe 20. PC Defense 12. All seven standard stations are available.

| Installed system | Rating | Capacity | Use |
|---|---|---:|---|
| Phaser arrays | d6 | 3 | Three adjustable Energy attacks at +8 each |
| Torpedo launchers | d4 | 2 | Two firing systems shared by photon +10 and quantum +12 ordnance | <!-- owned:row-61ce4ff46c8e25 -->
| Scientific | d12 with Highly Specialized d2 | 5 | d12 in the designated field, d10 elsewhere |
| Medical | d4 | 2 | Includes counseling |
| Engineering | d2 | 1 | Technical support |
| Shuttlebay | d6 | 3 | Standard operational bay |
| **Total** | | **16/16** | |

**Standard configuration.** Choose a narrow research field with the GM, such as temporal anomalies or xenobiology. The specialty governs both research complexity and the die added when the laboratory materially contributes. For example, a temporal laboratory can use d12 to compare conflicting timestamps from a single event. It uses d10 to identify microbes in a landing party’s samples. Apply the usual 7 AP refund and one-step capacity reduction for Highly Specialized d2.

**General survey configuration.** Replace the specialized facility with Scientific d10, with no facility Complication. Both configurations use five laboratory capacity steps and cost 35 AP for the facility after any refund.

**Overspecialized d4 · Scientific research.** Invoke this starframe Complication when limited stores, accommodations or support infrastructure hinder extended deployment. A long assignment alone is insufficient. This limitation is separate from the laboratory’s research focus.

### Nova as an NPC

Use Standard by default, with Defense 9, one turn and d20 + 2. Elite and Solo values appear below. Use one attack roll for the salvo and resolve each hit separately. Mark each system fired for the round.

- **Veteran Crew (Scientific Analysis).** Add 2 to Competence for relevant scientific tests.
- **Sensor Interference (Action).** Create a d8 Advantage that disrupts opposing sensors. Apply [§4.2](ref:rule.advantages) where the interference affects the task.
- **Emergency Power (1 Threat).** Immediately restore 2 Shields.
- **Tactics.** Identify a route through local hazards, interfere with targeting and withdraw when outgunned.

**Armament references.** [DITL](https://www.ditl.org/ship-page.php?ClassID=fednova) lists eleven arrays and two tubes. The [Starship Handbook](https://trek.escape-committee.co.uk/Starship%20Handbook.pdf#page=60) lists eleven arrays and three launchers. This game profile groups the arrays into three firing systems and uses two launchers.
