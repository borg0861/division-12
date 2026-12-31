# Star Trek RPG — Editorial style guide

Approved by the project owner, December 29, 2026. This guide applies to new writing and revisions of the rules, catalogs, instructional material, reference interfaces, and adventures. It is a companion to the visual design guide, not a definition of game mechanics. The indexed records remain the sole governing ruleset. Examples illustrating writing choices are not amendments.

## 1. Voice and narrative identity

Write as an experienced game designer speaking to fellow enthusiasts. Use the knowledge, patience, and philosophical optimism of a Starfleet Academy instructor and the curiosity, personality, and occasionally dry humor of an artifact specialist. The author addresses people playing a tabletop game, not an in-universe audience; in-universe voices belong in appropriate quotations, briefings, and sidebars.

The game is hopeful, curious, and grounded in the competence of its characters. Problems may be difficult, dangerous, morally complex, or tragic, but meaningful action, discovery, cooperation, and ingenuity matter. Convey optimism through the situations and choices described rather than repeatedly announcing the themes. Humor should arise from events and observations, not compulsory jokes, and should not undermine competence or trivialize suffering. Specificity is preferable to grand but empty statements.

Use the appropriate register:

| Register | Standard |
|---|---|
| Introductory and narrative | Warm, evocative, natural; establish possibilities and atmosphere. |
| Instructional | Friendly, practical, and progressive; explain what to do and how. |
| Mechanical | Direct, precise, complete, and economical. |
| Quick reference | Compact, independently useful, readily scanned. |
| GM guidance | Collegial and concrete; help exercise judgment. |
| Catalog | Description or personality where useful; readily identifiable effects and restrictions. |

### People before roles

The stories this game supports need not center on defeating an antagonist. Introduce people, communities, creatures, and intelligences as beings with purposes, capabilities, relationships, and circumstances. Their roles emerge from play. Avoid treating heroes and adversaries as fixed mechanical or moral categories. Hero, villain, adversary, opponent, ally, companion, rival, and stranger remain valid narrative descriptions when the context warrants.

Use *player character* (PC) and *nonplayer character* (NPC) when the controller or distinct mechanical procedure matters; use *character*, *person*, *crew member*, or another specific descriptor when it does not. GM-controlled characters may be allies, bystanders, opponents, or something else. Use NPC-specific categories (Minion, Standard, Elite, Solo) only as mechanical classifications. Distinguish the player from their character. Preserve stable IDs, schema keys, path names, anchors, and legacy search aliases; never expose implementation labels as narrative categories. The named Heroic difficulty remains a difficulty label, not a character category.

## 2. General writing standards

- Address players and GMs in the second person by default. Distinguish player from character where it matters. Use third person to describe entities, setting facts, or interactions where appropriate.
- Write coherent paragraphs with natural variation in sentence length and rhythm. Prefer familiar, exact words: use, spend, choose, before, if. Technical vocabulary belongs where it reflects the setting or a real mechanical distinction.
- Use American English, the Oxford comma, sentence-case headings, and contractions where natural, including instructional material. Use em dashes sparingly; semicolons and parentheses only where they help. Reserve exclamation marks principally for dialogue and intentional humor.
- Use bold for meaningful emphasis, mechanical labels, and important distinctions; avoid excessive bolding. Use italics for titles, suitable quotations, and occasional emphasis.
- Use selective capitalization: named resources, named mechanics, individual stats, specific traits and conditions (e.g., Plot Points, Agility, Lightning Reflexes, Impaired). Lowercase generic categories and vocabulary (attribute, asset, test, dice pool). **When uncertain, lean lowercase.** Preserve distinctions between proper names and ordinary words.
- Avoid formulaic antithesis (habitual “not just X, but Y”), compulsory trios, excessive em dashes, generic metaphors, unnecessary rhetorical questions, empty thematic claims, forced enthusiasm, repetitive concluding sentences, formulaic paragraph patterns, excessive signposting, filler transitions, and fragmented heading/bullet-heavy exposition.
- Do not require every section to introduce its importance or end with an inspirational maxim. Let good subject matter speak for itself. Avoid artificial word counts or absolute stylistic bans; review in context.

## 3. Mechanical language

Use the terminology register and owning canonical definitions. Use synonyms freely in descriptive writing, but not to obscure mechanical distinctions. A term such as activation may have a specific mechanical role; never replace it with turn simply because both occur in ordinary speech. Specific names, references and schema keywords are separate from display capitalization.

| Expression | Meaning |
|---|---|
| may | Optional action/effect |
| must | Mandatory action/requirement |
| can | Capability/possibility |
| cannot | Prohibition |
| add, remove, replace | Include, eliminate or substitute an element; do not conflate |
| ignore | Treat specified effect as inapplicable |
| spend, gain, recover | Deduct a cost, receive, or regain what was lost |
| instead | Replacement, not an additional benefit |
| when, if, unless | Trigger, requirement, exception |
| before, after, at the start/end | Timing relative to an identifiable event |
| until, once per, for each | Duration, frequency, scaling |

Distinguish adding dice, rolling, selecting, totaling and discarding. Use step up and step down for the defined operations; do not substitute a numerical increase. Keep requirements, trigger, cost, effect, target, duration, limits, and exceptions near the effect where applicable. Preserve flexibility where the governing rule permits it. Avoid legalese and overly conversational padding.

Use numerals for mechanical quantities; spell out narrative quantities naturally. Use d8, 2d8, d8 + d6 (dice combination), +2/−2, TN 7, named trait (d6), d4–d8 for a continuous range and d4/d8 for discrete options where the governing notation specifies it. Compound ratings use compact notation such as d12+d2 to distinguish a rating from a pool expression; do not change the data representation. Use a die progression such as d4 → d6 → d8 when helpful. Notation alone never establishes how dice are resolved. Preserve natural faces versus final totals, minimums versus bonuses, and other mechanical distinctions. State threshold inclusivity explicitly: at least, exceeds, up to, less than, or exactly; mathematical symbols may be appropriate in tables and reference cards.

Default to natural language. Use structured trigger/cost/effect blocks only when complexity warrants them. Main rules teach and explain; quick references condense in ordinary language; compact notation belongs in space-constrained tables, stat blocks, sheets, and interfaces. Use the lowest density consistent with the reader's needs, not cryptic formulae in the glossary.

## 4. Information architecture

Support learning, referencing, and exploring from a shared source. Introduce foundational concepts before their variants and interactions. Lead with the rule in reference material; narrative introductions may establish context first.

One concept has one canonical mechanical home. Contextual repetition is encouraged: repeat locally relevant requirements, effects and restrictions so the reader can apply the rule without chasing references, not entire unrelated systems. Summaries, examples, contextual copies, glossary entries and presentation layouts may differ without changing mechanical meaning. Resolve them through owning fields, shared blocks, or derived views as the architecture permits. A summary is not a second definition.

Use specific, descriptive cross-references with stable record IDs/anchors (not “above,” “click here,” or page-dependent prose). Preserve stable IDs; update dependencies and navigation only when authorized. Medium-specific links and page numbers are presentation responsibilities. Headings in reference chapters should identify what readers need; thematic headings are welcome in narrative material. Do not introduce sections or introductory/concluding paragraphs without a navigational or teaching purpose.

Use prose for coherent explanations; lists for independent details, numbered procedures for required order, tables for exact comparisons and values, and examples or callouts when genuinely useful. Distinguish governing rules, GM principles, examples, setting information, and explicitly optional rules using existing semantic blocks. An example or guideline cannot establish a missing mechanic.

Glossary entries define the concept, explain ordinary application, keep essential restrictions, and give a stable reference to the full rule. Every index entry should have a meaningful summary where source content supports it. If full application requires more detail, say so; do not imply a misleadingly complete rule. Tooltips and summaries must remain mechanically equivalent to owners. Avoid redundant “procedures and reference details” placeholders.

The Rulebook explains procedures. The Field Guide contains all catalogs, organized as Species; Archetypes (including qualifications); Skills & Specialties; Assets & Complications; Stunts; Equipment; Artifacts; Starships; Lifeforms & Individuals; and Anomalies & Phenomena. The unified Glossary presents concise definitions and related rule topics, with an at-the-table subset rather than a separate competing index. Use existing shared owned-block views to display applicable trait procedures in relevant entries; never create independent mechanical copies. Keep contextual repetition where it helps comprehension, but maintain one governing definition.

## 5. Content-family conventions

These are presentation conventions, not required schema fields. Omit empty or irrelevant sections. Description communicates usable facts; flavor conveys personality or atmosphere. Both can be useful, but flavor is optional and should earn its place. A description may be mechanically important even without a number.

| Family | Editorial emphasis |
|---|---|
| Assets and Complications | Identity, description where useful, effect, ratings, requirements; simple scaling in prose, distinct effects in a table. Complications are opportunities for characterization and interesting circumstances, not moral defects. Distinguish character from trait. |
| Species | Overview, relevant physiology, culture, portrayal considerations and mechanical profile where supported. Separate biology, culture and individual personality. Avoid cultural stereotypes or inventing data. |
| Skills and specialties | Scope of competence and representative examples, not exhaustive permissions. Clarify overlapping skills only where useful. |
| Divisions, ranks, qualifications, archetypes | Professional responsibilities, expertise, character possibilities, prerequisites, authority and mechanical relevance. |
| Equipment | Practical capabilities, access, effects, and limitations. Non-numerical capabilities matter; do not invent dice bonuses. |
| Artifacts | Appearance, known/suspected provenance, actual properties, activation, limitations, interference and containment where established. Distinguish observed knowledge from truth and GM rules; allow understated eccentricity. |
| Conditions | Lead with effect; distinguish severity, persistence, tenacity, removal and exceptions. Refer to shared procedures; repeat relevant exceptions. |
| Stunts, benefits and selectable effects | Prominent cost and immediate effect; eligibility, target, timing, duration, scaling and critical effects easy to find. Usually omit flavor. |
| Lifeforms & Individuals | Distinctive identity, behavior and objectives; operational statistics, attacks and abilities; practical encounter guidance. Opposition need not be malicious. |
| Starships, vehicles, systems and stations | Vessel role, capabilities, profile, distinctive characteristics and operational limits; prioritize the fast lookup of systems and station actions. |
| Setting, adventures, introductions and in-universe documents | Broad narrative freedom within the approved voice and setting facts. |

Predictability increases with frequency of in-play reference. Conditions, stunts and statistics require high consistency; traits, equipment, skills and systems moderate consistency; species, artifact, lifeform and starship descriptions allow more flexibility; narrative material is most flexible. Precision is equally important throughout.

## 6. Examples and GM guidance

Each example should have a teaching objective, use only needed complexity, and remain intelligible on its own. Ground examples in the setting: science, engineering, diplomacy, exploration, medicine, security, artifacts, personal responsibilities, starship operations, and combat as appropriate. Explain meaningful decisions as well as arithmetic. Use named recurring example characters when their profiles are separately approved; do not invent or finalize that cast during the editorial pass. Use other or anonymous participants when suitable. Do not make readers follow an example storyline.

Check applicable ratings, dice, natural faces, selected results, costs, modifiers, timing, and outcomes against canonical rules. Explicitly distinguish fictional uncertainty from mechanical uncertainty. Examples cannot silently resolve undefined interactions.

GM principles communicate philosophy, adjudication guidance helps exercise discretion, and practical advice offers techniques rather than new requirements. These distinctions do not require additional callout types. Explain design intent when it helps apply the finished rule; omit rejected alternatives and development history. Speak to a competent colleague; avoid scolding, universal judgments about good GMing, and arbitrary restrictions. Offer concrete possibilities. Preserve character competence, player agency, curiosity, cooperation, meaningful consequences, hope and wonder. Difficult circumstances need not have guaranteed success. Mystery belongs in fiction; clarity belongs in rules.

## 7. Workflow and validation

The archive, not this guide or historical Foundations/catalogs, defines current mechanics. Read AGENTS.md, reference/authority.yaml, content-index.json and ownership-manifest.json. Historical evidence can inform investigations but cannot silently restore a mechanic. Preserve explicitly optional rules, adopted playtest choices and unresolved deferred decisions. Do not add generic status fields.

Editors may refine phrasing, organization, headings, descriptive facts, notation, links, mechanically equivalent summaries and verified examples; remove redundancy and filler. User review is required for changing numbers, permissions, costs, scope, restrictions, thresholds, timing, exceptions, substantive new setting/catalog content, unresolved ambiguity or conflict, missing interactions, deletion of meaningful information, and schema/architecture changes.

Pass sequence:

1. Preparation: inventory, recoverable baseline, guide and representative pilot for approval.
2. Terminology: extract vocabulary, distinguish related concepts, normalize display form and track aliases.
3. Foundational rules: revise in dependency order.
4. Catalogs: apply family conventions, governed by core rules.
5. Instruction and narrative: refine voice, thematic prose and GM guidance.
6. Reference: derive and validate summaries, glossary and cross-references.
7. Examples: verify existing examples and address teaching gaps, with approved recurring characters when appropriate.
8. Final validation: assess mechanical equivalence, completeness, references, presentation, and natural voice.

For each phase keep a recoverable checkpoint, concise change summary, validation results, findings and current downloadable archive. See validation-procedure.md. Verify structured mechanics, semantics, fictional capabilities, dependencies, scope and exception handling. Automate structural, schema, reference, numeric and fixture checks; assist with terminology, consistency and ambiguity scans; rely on editorial judgment for readability, voice, humor and teaching. No arbitrary sentence-length or punctuation quotas.

Record consequential issues in findings.md; continue unaffected work. Consolidate related issues; flag genuine contradiction, ambiguity, missing definition/interaction, potential migration omission, content gap or structural constraint. State actual evidence and request only consequential decisions. Keep development records out of published prose.

Before a full pass, review a representative pilot of actual archive content with original/revised comparison and explicit owner mapping, preserving all mechanics and established fictional capabilities. Do not apply it to governing records before approval. Review the acceptance checklist in validation-procedure.md proportionately for each entry.

## Publication completeness and source-backed description

Approved after the representative pilot. Reference-ready does not necessarily mean publication-ready. Use three complementary layers: canonical mechanical definition, concise reference presentation, and richer instructional or descriptive prose. Preserve useful existing descriptive material; do not indiscriminately shorten it. Add useful explanations and examples at the appropriate level, rather than padding lookup entries. Keep all shared prose usable by both print and web presentation.

The owner authorizes source-backed descriptive enrichment when warranted. Prefer relatively authoritative setting sources (official Star Trek material and technical manuals; reliable reference works such as Memory Alpha, especially when they identify the relevant episode or publication). Verify factual details, paraphrase in our own voice, and record the source URL or publication/episode and relevant passage or section in an editorial provenance register. Distinguish setting description from game mechanics. Do not import another game's rules, create new capabilities or mechanical implications, or treat speculative/non-canon details as established canon. If a claim requires the owner's interpretation, campaign-specific creative content, or a new rule, record it as a finding and defer it. This permission does not confer mechanical authority on external sources.


## Field Guide species convention — approved Vulcan pilot

Open standalone species entries with a concise introduction. Put the complete mechanical profile next, including attribute ranges, package AP, and included, optional, learned, and recommended choices. Develop physiology, history, cultures, relationships, worldview, and portrayal after the mechanical profile, using meaningful flexible headings. People before roles remains the governing editorial principle.

Trait summaries explain the actual effect; rating displays, names and summaries are resolved from authoritative owner records. A species association may specify a rating, selection parameter, or scoped eligibility; it never duplicates the owning effect. Trait profiles contain complete effects and restrictions, including any applicable rating-dependent scope; stunts own SP cost, eligibility, effect, and critical changes. Shared procedures stay in the rules and are linked or rendered from owned blocks. Use a narrative species summary separately from structured AP, and use related record links rather than visible “Governing rules” headings. Organize presentation by content and reader needs, not HTML or site-specific styling embedded in canonical rules.

Apply this convention only to approved species slices. Inventory all existing values and shared dependencies, draft in readable form, flag uncertain or conflicting rules, secure owner decisions, and validate each authorized implementation before expanding. See `editorial/vulcan-pilot-implementation.md` and the consumer extension in `editorial/website-implementation-notes.md`.
