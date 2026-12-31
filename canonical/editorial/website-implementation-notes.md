# Website implementation handoff — final editorial archive

Use the current Library archive (latest revision; Vulcan pilot follows revision 21), not an earlier site, legacy Foundations file, or separately authored web rules. This document is an implementation handoff, not a site build. The canonical archive remains the source of truth.

## Consumer contract

1. Extract the archive. Run `python validation/validate-ruleset.py`; then `python scripts/export_ruleset.py --output ../ruleset-export` into a new or empty directory outside the archive.
2. Read `ruleset.json`: `records[id].metadata`, `records[id].path` (relative rendered Markdown), `records[id].role`, and `navigation`.
3. Use `navigation.entry_record` for the entry point, `chapters` and `sections` for the Rulebook, `field_guide.sections` for Field Guide browse, `glossary` for one search/browse experience, and `aliases` for old IDs. The older `catalogs` map remains compatible; do not treat it as a second catalog tree. IDs including `adversary.*`, `rule.heroic-tiers`, and `reference.personal-bestiary-guide` are deliberately stable internal identifiers, not labels. Use the actual metadata titles and section display labels.
4. Resolve `ref:record-id#anchor` links and section locators; keep explicit anchors stable, resolve aliases, and deep-link to the same canonical record from every view. Render Markdown tables, semantic callouts, and inline links accessibly. The compiler expands shared blocks and values; never expose raw view tokens, YAML front matter, or ownership markers to the reader.

## Information architecture

- **Rulebook:** chapter structure and full procedures; introductory People before roles principle and clear PC/NPC definitions.
- **Field Guide:** the ten sections exported in display order. Qualifications are an Archetypes subfilter; specialties are within Skill records; Consumables, weapons, armor, explosives and technology are Equipment subfilters. Minor Artifacts can also be discoverable through Artifacts search and links to their governing rules without creating duplicate records; Tribbles can be discoverable from Lifeforms & Individuals as well as their Anomalies & Phenomena encounter. Preserve one primary canonical destination per profile. Use existing guide and rule record links on each section. Add suitable affiliation, species, type, role and keyword filters where actual metadata supports them. Do not force moral roles or enemy labels. Encounter profiles can describe allies, rivals, strangers, villains, companions, or hazards according to context.
- **Glossary:** render definition matches before rule-topic matches for the same search relevance. Search case-insensitively across term and aliases, show concise summaries and direct primary links; offer related targets as appropriate. Legacy hero/adversary searches may discover the controller terms, but are not mechanical synonyms. The 25 at-the-table rows are a compact view in this same interface, not a separate player-facing glossary. Use contextual tooltip summaries with direct full-rule links.

## Publication and UX

Use the previously approved web-first design: clean high-contrast modern typography, vibrant color accents, an optional LCARS-inspired theme distinct from a proprietary interface, and readable watercolor-style original art if later supplied or authorized. The same content architecture supports print/PDF. Sticky header, clearly labeled collapsible Menu, Back to top after scrolling, and a compact collapsible in-page right-hand navigation on sufficiently wide screens only. Keep keyboard navigation, focus states, adequate touch targets and mobile table overflow. Use the previously approved heading/footer and clipped-corner GM guidance styling as appropriate. Do not use decorative numbers or clutter in catalog listings.

Use actual metadata for profile facts, not new independent stat copies. The checkpoint 12 presentation prototype (presentation-preview.py and structural-preview.md) demonstrates 235 profiles across five families. Draw summaries and badges from existing metadata; distinguish descriptive text and mechanics. Render the relevant trait owner blocks in each linked profile. Preserve the complete compiled body, including conditions, restrictions, stance/variant details, examples, configurations and exceptions. Do not suppress a shared table row or body context unless all its information is accessible in the same view. The 31 starframes without separately structured stations still have governing context; absence is not zero or a missing fictional capability. Joined Trill is a variable package; configurations and separable sections cannot be flattened into base profiles. Do not invent lore or expand unmodeled content without approval.

## Acceptance checks for the website conversation

- Exactly 761 canonical indexed records can be resolved at the Vulcan pilot checkpoint; all ten Field Guide sections account for 581 unique catalog records. All 215 Glossary entries remain searchable and each has a valid primary link.
- Links, legacy aliases, headings and anchors work from chapter, search, Field Guide, and contextual tooltips. NPC terminology is neutral; actual opponent descriptors remain contextual.
- Test Lightning Reflexes, Addiction, Holographic Individual, Borg Scout vs Romulan Scout, Joined Trill, Saber, Tricorder and Glass Cicada as representative consistency checks.
- Verify mobile navigation and long tables, desktop in-page navigation, keyboard/focus, contrast and accessible callouts. Test technical integration separately from the archive's mechanical validation.
- The Glass Cicada restoration/destruction decision is unresolved; present the existing activation rule only. The Vulcan pilot implements only the approved species and directly associated Trait definitions. No other species has been editorially migrated. Preserve outstanding decisions for the owner; no implicit rule additions.


## Vulcan pilot consumer extension

For structured species associations, prefer the additive `records[id].species_associations` object. The five trait lists distinguish included, optional rated, other physiological, learned, and recommended choices; variable-required traits can be resolved where the structured references are supplied. Skill recommendations are a separate list. These resolved entries derive the display title, rating display, parameters, and summary from stable owner IDs and the species association. The canonical owner is still `records[trait_ref]`; the export is a view, not a second definition. Older profiles that remain name-only retain their existing metadata.

Display a short species introduction, then the mechanical profile (package AP, attribute ranges, included and optional traits, learned choices). Place substantive physiology, history, culture, and roleplaying guidance afterward. Expand trait details from the linked owner record. The species body compiled from canonical tokens also follows this sequence; do not add a duplicate mechanical table above it. Related record links belong in navigation/context, not a section called “Governing rules.”

The Mind Meld advancement includes a structured paid-difference relationship; Katric Transfer has a Mind Meld minimum and training/approval requirements. When a structured relationship is present, use it for character creation checks without inferring satisfaction of narrative requirements. Environmental and sensory parameters identify a selected expression, not a separate trait or free grant. Treat this as a compatible extension only: do not interpret absent structured data on older species as a restriction or as automatic eligibility. The Nerve Pinch Asset and Stunt share a display name but remain distinct record IDs.
