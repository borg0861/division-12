---
id: qualification.starfleet-science-officer
type: qualification
title: Starfleet Science Officer
summary: "Conduct surveys and interpret standard scans at Science. Fixed d8; 6 AP after training, assessment and skill prerequisites."
source: Skills and Specialties · Professional Qualifications
audience: both
glossary: false
stats:
  ap: 6
  rating: d8
  organization: Starfleet
  general_skills: One relevant science d6, Computer Systems and Perception d4
  required_specialty: A scientific field used in mission surveys (Astrophysics or
    Xenobiology)
  station_and_routine_duties: Science · Conduct surveys and interpret standard scans
  skill_requirements:
  - scope: One relevant science
    minimum_rating: d6
  - any_of:
    - Computer Systems
    minimum_rating: d4
  - any_of:
    - Perception
    minimum_rating: d4
  specialty_requirements:
  - scope: A scientific field used in mission surveys
    minimum_rating: d8
    ordinary: true
    parent_minimum_rating: d6
  training_and_assessment_required: true
  induction_required: false
related:
- rule.foundation-9-3-professional-qualifications
---

# Starfleet Science Officer

| General Skills | Required Specialty | Station and routine duties |
|---|---|---|
| {{value:qualification.starfleet-science-officer::/stats/general_skills}} | {{value:qualification.starfleet-science-officer::/stats/required_specialty}} | {{value:qualification.starfleet-science-officer::/stats/station_and_routine_duties}} |

{{block:qualification.starfleet-bridge-officer::b-f473cab0427063}}
