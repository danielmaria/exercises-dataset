# AGENTS.md — Exercises Dataset

Static dataset of 1,324 gym exercises (JSON + thumbnails + GIFs) that other projects consume over HTTP, plus a single-page gallery. This is a fork (`danielmaria/exercises-dataset`) of `hasaneyldrm/exercises-dataset`, and its data has diverged from upstream.

There is no build step, package manager, linter or test suite.

## Commands
```bash
python3 -m http.server 8000 --bind 127.0.0.1   # serve the gallery at http://127.0.0.1:8000

# validate the data against the schema (needs the Python package jsonschema); no output = valid
python3 -c "import json, jsonschema; jsonschema.validate(json.load(open('data/exercises.json')), json.load(open('data/exercises.schema.json')))"

sh scripts/direct-net.sh git push origin main  # push without the proxy (also deploys, see below)
```

## Network and pushing
- The machine's shell exports a corporate proxy that is often unreachable, so a plain `git push`, `git fetch` or `curl` can fail. Run network commands through `sh scripts/direct-net.sh <cmd>`, which bypasses the proxy for that one command only.
- Never change `~/.zshrc` or the global git config to work around the proxy.
- The remote is HTTPS; git gets credentials from the macOS keychain. The `gh` CLI is not installed.
- Every push to `main` triggers `.github/workflows/deploy.yml`: it validates `data/exercises.json` against the schema, then publishes a staged `_site/` (only `index.html`, `data/exercises.json`, `images/`, `videos/`) to GitHub Pages. Other committed files (scripts, docs, `.github`) are not published.

## Data
- `data/exercises.json` is the source of truth; `data/exercises.schema.json` describes it. The schema sets `additionalProperties: false`, so adding a field or a language means updating the schema too.
- `instruction_steps` holds arrays of steps in **`en` and `pt` only**, both required.
- Media files are named `images/{id}-{media_id}.jpg` and `videos/{id}-{media_id}.gif` (the "videos" are GIFs). Every record has both files and there are no orphans; keep it that way. `category` always equals `body_part`.
- Media is © Gym visual, not MIT: keep it at 180×180 and keep each record's `attribution` field (see `NOTICE.md`).

## Gallery (`index.html`)
- Vanilla HTML/CSS/JS. It loads `data/exercises.json` at startup with `fetch()`, so it must be served over HTTP (opening the file directly will not load data). Names are objects `{en, pt}`; search matches both names, accent-insensitively.
- Images and GIFs load from the relative `images/` and `videos/` paths. State lives in one `state` object; `applyFilters()` re-renders the grid, and more cards are appended by infinite scroll.

## Known gaps
- The "DB Setup" script at the end of `index.html` refers to elements that no longer exist in the markup, so it throws on load. The gallery is unaffected because `init()` runs first. Its SQL template still uses the old upstream column layout.
- `README.md` is out of date: it lists the 10 upstream languages, and its raw URLs point at the upstream repository, not this fork's data.
