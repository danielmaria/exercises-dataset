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
- Every push to `main` triggers `.github/workflows/deploy.yml`, which publishes the **whole repository root** to GitHub Pages. Any committed file becomes public on the site.

## Data
- `data/exercises.json` is the source of truth; `data/exercises.schema.json` describes it. The schema sets `additionalProperties: false`, so adding a field or a language means updating the schema too.
- `instruction_steps` holds arrays of steps in **`en` and `pt` only**, both required.
- Media files are named `images/{id}-{media_id}.jpg` and `videos/{id}-{media_id}.gif` (the "videos" are GIFs). Every record has both files and there are no orphans; keep it that way. `category` always equals `body_part`.
- Media is © Gym visual, not MIT: keep it at 180×180 and keep each record's `attribution` field (see `NOTICE.md`).

## Gallery (`index.html`)
- Self-contained vanilla HTML/CSS/JS. It does **not** fetch `data/exercises.json`: a full copy of the dataset is inlined as `const EXERCISES = [...]` on one ~12 MB line. Never print or read that line whole; use `cut -c1-200 index.html` or search with trimmed output.
- Images and GIFs load from the relative `images/` and `videos/` paths. State lives in one `state` object; `applyFilters()` re-renders the grid, and more cards are appended by infinite scroll.

## Known gaps
- The inlined copy in `index.html` is out of date: it has the older upstream format (`instructions` plus 10 languages, no `pt`). Editing `data/exercises.json` does not change the gallery. The modal's language list is also hardcoded without `pt`.
- The "DB Setup" script at the end of `index.html` refers to elements that no longer exist in the markup, so it throws on load. The gallery is unaffected because `init()` runs first.
- `README.md` is out of date: it lists the 10 upstream languages, and its raw URLs point at the upstream repository, not this fork's data.
