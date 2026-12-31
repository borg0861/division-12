# Division 12

A web-first static RPG rules reference. This branch is development infrastructure, not a released site.

## Run locally

Install Python 3.12+, Pandoc, and (for browser tests) Chromium. No Node build system is required.

```sh
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
python canonical/validation/validate-ruleset.py --public-source
python canonical/scripts/export_ruleset.py --output build/export
python site/build.py --export build/export --output build/site --base /
python -m http.server 8000 --directory build/site
```

Open http://localhost:8000/. Delete the generated build/export and build/site directories before rebuilding. Never edit output.

## Edit the project

- `canonical/`: authoritative modular Markdown and YAML records, navigation, schemas, compiler and regressions. See its AGENTS.md.
- `design-system/`: shared CSS, renderer, interaction components, approved art. See its AGENTS.md.
- `site/build.py`: routing and shared page layout; no gameplay logic.
- `site/`: website checks. GitHub Actions validates and builds on development, but does not deploy.

Edit Markdown in GitHub or locally. Use the index to find an owner; retain IDs and anchors. Run the canonical validation gate, then export and build. For structured changes consult the ownership manifest and update dependent fields. Generated pages are never separate rules authority.

## Publication

The development branch is visible because the repository is public. Raw historical sources, original source excerpts, old prototypes and private development logs are not included. The original full archive remains private in ChatGPT Library. The public checkout validator explicitly verifies that historical files are absent; the full archive validator was run before import.

To publish only after owner approval: merge reviewed development into main, choose Settings → Pages → GitHub Actions, then manually run the Deploy Pages workflow on main with the approval input enabled. Set up the github-pages environment and protect main as desired. The workflow will not publish on push or from any branch other than main. The project URL base is /division-12/.

Final rights and credit wording must be supplied before release. The draft footer intentionally makes no licensing claims.

## Architecture decision

Use the existing Python/Pandoc generator and framework-neutral HTML components rather than introduce Astro. The design system already validates 18 families; the canonical compiler and validator are Python. A second template implementation would duplicate the rendering contract. Astro may be reconsidered if the site needs framework-specific composition later. Use base-aware static record destinations, aliases, Field Guide and glossary generated from one export.

Imported canonical archive revision 22; design-system revision 13 (0.4.6). The earlier core-resolution and standalone Vulcan/gallery prototypes are visual references only. Current Vulcan trait content is generated from the canonical structured associations and linked owner records, not the stale draft sample. Art is a web-size rendition of the supplied image.

For a real browser test with the same GitHub Pages base, generate a fresh site with `--base /division-12/`, install Playwright (`pip install playwright==1.51.0` and `python -m playwright install chromium`), and run `python site/browser_smoke.py --site build/site`. CI installs its own Chromium runtime.
