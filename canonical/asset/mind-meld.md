---
id: asset.mind-meld
type: asset
title: Mind Meld
summary: Advance Touch Telepathy into trained, touch-based mental contact; higher ratings permit memories, difficult links, and exceptional mental restoration.
source: Foundations §§12.3, 12.5, 12.6; Vulcan pilot decision
audience: both
glossary: true
related:
- asset.touch-telepathy
- rule.foundation-12-5-shared-expressions-and-cultural-choices
- rule.foundation-8-2-price-every-step
- rule.foundation-12-3-mixed-ancestry-optional-advanced-rule
- asset.katric-transfer
stats:
  ratings: d6/d8/d10/d12
  classic_page_or_origin: Foundations §§12.3, 12.5, 12.6; Vulcan pilot decision
  rating_progression:
    mode: discrete
    values:
    - 6
    - 8
    - 10
    - 12
  advances_from:
    trait_ref: asset.touch-telepathy
    minimum_rating: d4
    cost: difference
    replaces: true
  requirements:
    training: true
    physical_contact: true
---

# Mind Meld

{{value:asset.mind-meld::/summary}}

**Rating:** {{value:asset.mind-meld::/stats/ratings}}

## Effect {#effect}

Mind Meld is an Unusual Asset and the trained development of Touch Telepathy. It requires physical contact at every rating, including d12. Follow the [shared psychic contact and resistance rules](ref:rule.foundation-12-5-shared-expressions-and-cultural-choices), adding the Trait die to appropriate tests when an outcome is uncertain. Routine willing contact with compatible minds is automatic within the ability’s scope.

The following cumulative capabilities are specific to Mind Meld and override the general telepathy rating guidance where they differ.

| Rating | Additional capability |
|---|---|
| d6 | Willingly exchange thoughts. |
| d8 | Access memories or unresponsive minds, including memory access earlier than the general telepathy progression permits. |
| d10 | Navigate mental barriers or suppressed memories. |
| d12 | Attempt exceptional mental restoration or transfer complex impressions. |

Physical contact remains required for every capability. Exceptional mental restoration is within the d12 technique’s scope, not automatic healing or a specified recovery tier. The GM establishes the uncertainty and resolves the attempt under shared extraordinary ability rules. Mind Meld does not independently grant psychic control, psychic attacks, memory alteration, projection, shielding, or transfer of a katra or consciousness. [Katric Transfer](ref:asset.katric-transfer) is learned separately.

## Acquisition and advancement {#acquisition}

Advance [Touch Telepathy](ref:asset.touch-telepathy) d4 into Mind Meld with appropriate training. Pay the additional rating steps under [Price every step](ref:rule.foundation-8-2-price-every-step); the trained rating replaces the inherited rating. It is not a separate die added alongside Touch Telepathy. Mixed-ancestry PCs who inherit the full touch expression have the same progression under the [mixed ancestry rules](ref:rule.foundation-12-3-mixed-ancestry-optional-advanced-rule).
