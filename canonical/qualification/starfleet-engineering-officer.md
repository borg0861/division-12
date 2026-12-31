---
id: qualification.starfleet-engineering-officer
type: qualification
title: Starfleet Engineering Officer
summary: "Diagnose faults, repair ship systems and reroute power at Engineering. Fixed d8; 6 AP after training, assessment and skill prerequisites."
source: Skills and Specialties · Professional Qualifications
audience: both
glossary: false
stats:
  ap: 6
  rating: d8
  organization: Starfleet
  general_skills: Engineering d6, Computer Systems and Physical Sciences d4
  required_specialty: Shipboard engineering (Power Systems or Damage Control)
  station_and_routine_duties: Engineering · Diagnose faults, repair systems and reroute
    power
  skill_requirements:
  - any_of:
    - Engineering
    minimum_rating: d6
  - any_of:
    - Computer Systems
    minimum_rating: d4
  - any_of:
    - Physical Sciences
    minimum_rating: d4
  specialty_requirements:
  - scope: Shipboard engineering
    minimum_rating: d8
    ordinary: true
    parent_minimum_rating: d6
  training_and_assessment_required: true
  induction_required: false
related:
- rule.foundation-9-3-professional-qualifications
---

# Starfleet Engineering Officer

| General Skills | Required Specialty | Station and routine duties |
|---|---|---|
| {{value:qualification.starfleet-engineering-officer::/stats/general_skills}} | {{value:qualification.starfleet-engineering-officer::/stats/required_specialty}} | {{value:qualification.starfleet-engineering-officer::/stats/station_and_routine_duties}} |

{{block:qualification.starfleet-bridge-officer::b-f473cab0427063}}
