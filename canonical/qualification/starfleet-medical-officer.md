---
id: qualification.starfleet-medical-officer
type: qualification
title: Starfleet Medical Officer
summary: "Assess patients and provide routine shipboard medical care. Fixed d8; 6 AP after training, assessment and skill prerequisites."
source: Skills and Specialties · Professional Qualifications
audience: both
glossary: false
stats:
  ap: 6
  rating: d8
  organization: Starfleet
  general_skills: Medicine d6, Life Sciences and Perception d4
  required_specialty: Clinical care (Emergency Medicine or Diagnostics)
  station_and_routine_duties: Medical · Assess patients and deliver routine shipboard
    care
  skill_requirements:
  - any_of:
    - Medicine
    minimum_rating: d6
  - any_of:
    - Life Sciences
    minimum_rating: d4
  - any_of:
    - Perception
    minimum_rating: d4
  specialty_requirements:
  - scope: Clinical care
    minimum_rating: d8
    ordinary: true
    parent_minimum_rating: d6
  training_and_assessment_required: true
  induction_required: false
related:
- rule.foundation-9-3-professional-qualifications
---

# Starfleet Medical Officer

| General Skills | Required Specialty | Station and routine duties |
|---|---|---|
| {{value:qualification.starfleet-medical-officer::/stats/general_skills}} | {{value:qualification.starfleet-medical-officer::/stats/required_specialty}} | {{value:qualification.starfleet-medical-officer::/stats/station_and_routine_duties}} |

{{block:qualification.starfleet-bridge-officer::b-f473cab0427063}}
