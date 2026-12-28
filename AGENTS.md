# 2026 reading list

From this directory, run `uv run --no-project python -m http.server 8876 --bind 127.0.0.1 --directory public` and open <http://127.0.0.1:8876/> or <http://127.0.0.1:8876/rosinality.html>. To publish on the main website, deploy the **contents** of `public/` at `/papers/`. Do not publish this project directory itself.

To edit `src/notes-draft.md`, run `uv run --no-project python src/edit_notes.py` and open <http://127.0.0.1:8877/>. Saving writes only to the local draft; recovery copies go in `.cache/notes-recovery/`.

To publish saved note edits, run `uv run src/publish_notes.py` and then rebuild:

```sh
uv run --no-project python src/build.py
uv run src/build_rosinality.py
```

The main list uses `src/papers.md`, `src/edits.json`, and `src/rosinality-imports.json`. Use `edits.json` for corrections and picks. Add `--refresh` to either build command to look up missing metadata or affiliations. Rosinality’s papers and descriptions come from `.cache/rosinality_2026.csv`; its additional picks and topic overrides live in `src/rosinality-selected.txt` and `src/rosinality-topics.json`.

To rebuild the Sankey PNGs in `public/img/figures/`, run `uv run sankey/reading_sankey.py` for the main list or `uv run sankey/reading_sankey.py --rosinality` for Rosinality’s list.
