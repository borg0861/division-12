# Division 12

A web-first static RPG rules reference. This project builds the public Division 12 reference website.

## Run locally

Install Python 3.12+, Pandoc, Ruby 3.3+, Bundler, and (for browser tests) Chromium. No Node build system is required.

```sh
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
bundle install
python canonical/validation/validate-ruleset.py --public-source
python canonical/scripts/export_ruleset.py --output build/export
python site/build.py --export build/export --output build/jekyll-source --base /
bundle exec jekyll build --source build/jekyll-source --destination build/site --config build/jekyll-source/_config.yml --baseurl ""
python -m http.server 8000 --directory build/site
```

Open http://localhost:8000/. Delete the generated build/export, build/jekyll-source and build/site directories before rebuilding. Never edit output.

## Edit the project

- `canonical/`: authoritative modular Markdown and YAML records, navigation, schemas, compiler and regressions. See its AGENTS.md.
- `design-system/`: shared CSS, renderer, interaction components, approved art. See its AGENTS.md.
- `site/build.py`: prepares canonical content and component fragments for Jekyll; no gameplay logic.
- `jekyll/_layouts/`, `_includes/` and `_config.yml`: standard Jekyll presentation templates and configuration; edit these for the site shell and general layout changes.
- `site/`: website checks. GitHub Actions validates and builds on development, but does not deploy.

Edit Markdown in GitHub or locally. Use the index to find an owner; retain IDs and anchors. Run the canonical validation gate, then export and build. For structured changes consult the ownership manifest and update dependent fields. Generated pages are never separate rules authority.

## Publication

The development branch is visible because the repository is public. Raw historical sources, original source excerpts, old prototypes and private development logs are not included. The original full archive remains private in ChatGPT Library. The public checkout validator explicitly verifies that historical files are absent; the full archive validator was run before import.

The owner approved initial public publication. Choose Settings → Pages → GitHub Actions. The Deploy Pages workflow automatically builds, validates, and publishes pushes to main; it can also be run manually on main. Development changes do not deploy. Merge reviewed work into main to publish it. The project URL base is /division-12/. The initial footer identifies this as an unofficial, noncommercial fan project; detailed artwork credits may be refined later.

## Architecture decision

Use Jekyll as the website generator, with Liquid layouts and includes in jekyll/. Retain the existing Python/Pandoc canonical rules compiler and tested shared component renderer so mechanics are not duplicated. The preparation step writes generated front-matter HTML and assets into build/jekyll-source; Jekyll assembles and publishes the static site. Never edit generated content. Keep base URL flags consistent between the preparation and Jekyll steps.

Imported canonical archive revision 22; design-system revision 13 (0.4.6). The earlier core-resolution and standalone Vulcan/gallery prototypes are visual references only. Current Vulcan trait content is generated from the canonical structured associations and linked owner records, not the stale draft sample. Art is a web-size rendition of the supplied image.

For a real browser test with the same GitHub Pages base, generate a fresh site with `--base /division-12/`, install Playwright (`pip install playwright==1.51.0` and `python -m playwright install chromium`), and run `python site/browser_smoke.py --site build/site`. CI installs its own Chromium runtime.

## Website organization

The approved reading order is documented in [docs/website-architecture.md](docs/website-architecture.md). Edit [site/architecture.yaml](site/architecture.yaml) to move or group existing canonical IDs without changing their permanent record routes. The build fails on missing or duplicated chapter records. For an explicit architecture regression run:

```sh
python site/architecture_regression.py --export build/export
```

The RPG Field Guide retains the canonical ten-section index. The setting-facing portal presents nine categories, combining artifacts/anomalies into one gateway while preserving the existing routes. The separate `site/setting_content.yaml` manifest maps stable setting-only IDs to approved editorial Markdown in `docs/`, links them to existing canonical records, and reads the source-provenance YAML maps. `site/reading_mode.yaml` controls the setting chapter order and source excerpts. Add setting-only content here, not to the mechanical rules index. Each record gets a permanent `records/<id>/` route and is searchable in both modes. The four-play-only mechanical catalog links remain available in Play. Ni'Var is explicitly marked for the later Discovery era; other entries use era-specific sections only where needed. Search, mini entries and contextual previews are generated from the canonical export and explicitly mapped setting sources, so there are no hand-maintained summaries or separate search data files. The home layout and creation-step progress are stored only in the reader's browser. No account, analytics, or server is required.
