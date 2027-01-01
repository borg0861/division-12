# Design recovery contract

Baseline: production main, b95dbfa; recovery based on development to preserve later approved setting documents. Live inspection found the homepage's primary choices below the fold, empty in-page navigation, oversized species artwork, indistinct catalog/reading surfaces, and an unstyled creation list. The design system stays the single visual authority.

- Editorial publication, not a generic documentation app: near-white paper, ink, purple insignia accent, generous measured typography, existing semantic colors, shoulders, triplets, dice, resource and footer geometry. No LCARS imitation or new fictional art.
- Immediate Explore and Play paths; approved welcome remains available and retains its compact/full preference. The approved Penrose emblem establishes identity; Vulcan uses its existing art. No fake thumbnails for unillustrated entries.
- On-page navigation appears only with actual targets on wide screens. Compact sticky header exposes Menu and Search. Descriptive cards, native disclosures, chapter links, and guided steps use shared components. No new rules or content authorities.
- Six representative routes: home, /universe/, /rulebook/playing/core/tests-and-dice/, /rulebook/character/creation/, /records/species.vulcan/, /field-guide/species/. Check both reading modes, keyboard and touch, responsive overflow, canonical links and print. The production branch must not be changed before owner review.

## Iteration findings

First real-browser desktop and 390px responsive review: primary home paths are now above the fold, empty side rails are removed, and all six templates are readable. Second pass addresses image cropping, restores the approved floating hero header, distinguishes nested rule heading levels, adds source-backed descriptive snippets to catalog minis, removes redundant species labels, expands mobile catalog search, and adds a branded welcome tile to Explore. These changes are presentation-only. The first PR workflow passed all canonical, Jekyll, link, browser and screenshot gates; verify the final revision independently.
