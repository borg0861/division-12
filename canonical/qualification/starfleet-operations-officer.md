---
id: qualification.starfleet-operations-officer
type: qualification
title: Starfleet Operations Officer
summary: "Coordinate systems and resource allocation at Operations/Communications. Fixed d8; 6 AP after training, assessment and skill prerequisites."
source: Skills and Specialties · Professional Qualifications
audience: both
glossary: false
stats:
  ap: 6
  rating: d8
  organization: Starfleet
  general_skills: Computer Systems d6, Engineering and Administration d4
  required_specialty: Shipboard systems coordination (Power Systems or Communications)
  station_and_routine_duties: Operations/Communications · Coordinate systems and resource
    allocation
  skill_requirements:
  - any_of:
    - Computer Systems
    minimum_rating: d6
  - any_of:
    - Engineering
    minimum_rating: d4
  - any_of:
    - Administration
    minimum_rating: d4
  specialty_requirements:
  - scope: Shipboard systems coordination
    minimum_rating: d8
    ordinary: true
    parent_minimum_rating: d6
  training_and_assessment_required: true
  induction_required: false
related:
- rule.foundation-9-3-professional-qualifications
---

# Starfleet Operations Officer

| General Skills | Required Specialty | Station and routine duties |
|---|---|---|
| {{value:qualification.starfleet-operations-officer::/stats/general_skills}} | {{value:qualification.starfleet-operations-officer::/stats/required_specialty}} | {{value:qualification.starfleet-operations-officer::/stats/station_and_routine_duties}} |

{{block:qualification.starfleet-bridge-officer::b-f473cab0427063}}
