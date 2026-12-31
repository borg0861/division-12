# Canonical authoring tree (public-source checkout)

The indexed modular rules are the authoritative content. Start with AGENTS.md, reference/authority.yaml, reference/content-index.json, and reference/ownership-manifest.json. Update owning records, not generated copies. See editorial/style-guide.md for editorial standards.

Historical source snapshots and migration reports are deliberately absent from the public repository. The full original Library archive is retained separately. Validate the public-source checkout with `python validation/validate-ruleset.py --public-source`. The normal archive validator remains available for a complete historical archive; do not add historical files here. Export with scripts/export_ruleset.py to an empty directory outside this canonical tree.
