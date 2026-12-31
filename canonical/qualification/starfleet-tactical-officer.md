---
id: qualification.starfleet-tactical-officer
type: qualification
title: Starfleet Tactical Officer
summary: "Operate standard Starfleet weapons and coordinate salvos at Tactical. Fixed d8; 6 AP after training, assessment and skill prerequisites."
source: Skills and Specialties · Professional Qualifications
audience: both
glossary: false
stats:
  ap: 6
  rating: d8
  organization: Starfleet
  general_skills: Weapon Systems d6, Perception and Computer Systems d4
  required_specialty: Operation of a shipboard weapon (Shipboard Phaser Arrays or
    Photon Torpedo Launchers)
  station_and_routine_duties: Tactical · Operate standard Starfleet weapons and coordinate
    salvos
  skill_requirements:
  - any_of:
    - Weapon Systems
    minimum_rating: d6
  - any_of:
    - Perception
    minimum_rating: d4
  - any_of:
    - Computer Systems
    minimum_rating: d4
  specialty_requirements:
  - scope: Operation of a shipboard weapon
    minimum_rating: d8
    ordinary: true
    parent_minimum_rating: d6
  training_and_assessment_required: true
  induction_required: false
related:
- rule.foundation-9-3-professional-qualifications
---

# Starfleet Tactical Officer

| General Skills | Required Specialty | Station and routine duties |
|---|---|---|
| {{value:qualification.starfleet-tactical-officer::/stats/general_skills}} | {{value:qualification.starfleet-tactical-officer::/stats/required_specialty}} | {{value:qualification.starfleet-tactical-officer::/stats/station_and_routine_duties}} |

{{block:qualification.starfleet-bridge-officer::b-f473cab0427063}}
