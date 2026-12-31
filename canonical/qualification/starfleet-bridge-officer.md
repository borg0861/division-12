---
id: qualification.starfleet-bridge-officer
type: qualification
title: Starfleet Bridge Officer
summary: "Stand watch, assess readiness, coordinate departments and direct emergency responses at Command. Fixed d8; 6 AP after training, examination and skill prerequisites."
source: Skills and Specialties · Professional Qualifications
audience: both
glossary: false
stats:
  ap: 6
  rating: d8
  organization: Starfleet
  general_skills: Discipline and Influence d4, Knowledge or Administration d6
  required_specialty: Starfleet Regulations and one professional Specialty outside
    the Command Department
  station_and_routine_duties: Command · Stand watch, coordinate departments and direct
    emergency responses
  skill_requirements:
  - any_of:
    - Discipline
    minimum_rating: d4
  - any_of:
    - Influence
    minimum_rating: d4
  - any_of:
    - Knowledge
    - Administration
    minimum_rating: d6
  specialty_requirements:
  - scope: Starfleet Regulations
    minimum_rating: d8
    ordinary: true
    parent_minimum_rating: d6
  - scope: One professional Specialty outside the Command Department
    minimum_rating: d8
    ordinary: true
    parent_minimum_rating: d6
  training_and_assessment_required: true
  induction_required: false
related:
- rule.foundation-9-3-professional-qualifications
---

# Starfleet Bridge Officer

| General Skills | Required Specialty | Station and routine duties |
|---|---|---|
| {{value:qualification.starfleet-bridge-officer::/stats/general_skills}} | {{value:qualification.starfleet-bridge-officer::/stats/required_specialty}} | {{value:qualification.starfleet-bridge-officer::/stats/station_and_routine_duties}} |

Complete the organization’s training and assessment, and meet the listed skill prerequisites. Required ordinary Specialties must be d8 or higher, with their normal d6 parent. Purchase the Qualification for 6 AP. [Professional Qualifications](ref:rule.foundation-9-3-professional-qualifications). <!-- owned:b-f473cab0427063 -->

Complete bridge training and pass the Bridge Officer examination. Both required ordinary Specialties must be d8 or higher with their normal d6 parents. Once eligible, a PC may spend 6 AP to use this Qualification for standard Starfleet bridge duties, including assessing readiness, interpreting reports, managing watches, implementing emergency procedures and coordinating personnel during a senior officer’s absence. <!-- owned:b-5dc42e998d18b7 -->

The Qualification gives access to the Command station’s passive benefit and Coordinate Crew. Other stations retain their own requirements. A physician standing watch can direct Engineering to contain a breach, but personally stabilizing the core calls for the physician’s own technical expertise. <!-- owned:b-c3822c92d2e6f2 -->

Passing the examination is required for permanent command under Foundations §12.11. Buying the Qualification is optional. Temporary succession and emergency command require neither. <!-- owned:b-da51d13fe6ab38 -->
