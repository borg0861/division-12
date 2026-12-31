---
id: archetype.physician
type: archetype
title: Physician
summary: Medicine d6 (Diagnostics d10, Internal Medicine, Emergency Medicine) • Life
  Sciences d6 (Anatomy) • Perception d4
source: Professional Archetypes / Medical
audience: both
glossary: false
stats:
  ap: 39
  after_academy: '30'
  qualification_path: Medical
  investments:
  - skill: Medicine
    rating: d6
    specialties:
    - name: Diagnostics
      rating: d10
    - name: Internal Medicine
      rating: d8
    - name: Emergency Medicine
      rating: d8
  - skill: Life Sciences
    rating: d6
    specialties:
    - name: Anatomy
      rating: d8
  - skill: Perception
    rating: d4
    specialties: []
package_type: professional
---

# Physician

Diagnose illness, treat injuries, and manage medical emergencies.

{{value:archetype.physician::/stats/investments::investments}}
