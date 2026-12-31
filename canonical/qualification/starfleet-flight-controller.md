---
id: qualification.starfleet-flight-controller
type: qualification
title: Starfleet Flight Controller
summary: "Fly standard Starfleet craft and plot courses at Helm. Fixed d8; 6 AP after training, assessment and skill prerequisites."
source: Skills and Specialties · Professional Qualifications
audience: both
glossary: false
stats:
  ap: 6
  rating: d8
  organization: Starfleet
  general_skills: Piloting d6, Perception and Engineering d4
  required_specialty: Spacecraft piloting (Shuttles or Starships)
  station_and_routine_duties: Helm · Fly standard Starfleet craft and plot courses
  skill_requirements:
  - any_of:
    - Piloting
    minimum_rating: d6
  - any_of:
    - Perception
    minimum_rating: d4
  - any_of:
    - Engineering
    minimum_rating: d4
  specialty_requirements:
  - scope: Spacecraft piloting
    minimum_rating: d8
    ordinary: true
    parent_minimum_rating: d6
  training_and_assessment_required: true
  induction_required: false
related:
- rule.foundation-9-3-professional-qualifications
---

# Starfleet Flight Controller

| General Skills | Required Specialty | Station and routine duties |
|---|---|---|
| {{value:qualification.starfleet-flight-controller::/stats/general_skills}} | {{value:qualification.starfleet-flight-controller::/stats/required_specialty}} | {{value:qualification.starfleet-flight-controller::/stats/station_and_routine_duties}} |

{{block:qualification.starfleet-bridge-officer::b-f473cab0427063}}
