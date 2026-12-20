# AGENTS.md: how to find and update facts in this repository

This repository is a guide to building modular, jam-free Refined Stone and Glass Panel production in **Moon Sweepers 1.1.1** (Mk 5 belts, Standard difficulty). It is designed and simulated, **not yet tested in the game**.

## Finding things

1. Read `llms.txt` (short) or `INDEX.md` (full table). Every Markdown file has front matter: `title`, `topic`, `tags`, `status`.
2. Pick the file whose tags match the question. Files are small and answer one question each.
3. For **numbers**, use `data/*.csv`. Prose may repeat a number, but the CSV decides.
4. For **trust**, read the file's `status` and `reports/verification-status.md`.
5. Unknown term or notation (`S2`, `2→1`, "module", "half", "trunk"): `reference/glossary.md`.

## Where each kind of fact lives

| Fact | Source of truth (edit this) | Derived places (do not edit) |
|---|---|---|
| Recipes, cycle time, kW | `data/recipes.csv` | `reference/recipes.md` table, module kW/cost |
| Standard prices | `data/prices-standard.csv` | `docs/05` price table, module costs |
| Belt tiers, unlock prices, belt estimates | `data/belts.csv` | `reference/belts.md`, `docs/04` trunk table |
| What a module is made of | `data/module-machines.csv`, `data/modules.csv` | `data/builds.csv`, builds table, images |
| Which builds to compare | `data/build-defs.csv`, `data/power-scenarios.csv` | builds and power tables, README table |
| Player's grid (generation, storage, load, night) | `data/grid.csv` | `docs/05` power table |
| Item weights and base sale prices | `data/products.csv` | base value per minute in images and README |
| Wiring, flows, reasons | `docs/*.md`, `reference/*.md`, `reports/*.md` | |
| Diagrams with wiring detail | `guide/index.html` (hand-drawn SVG) | |

Never edit text between `<!-- BEGIN:name -->` and `<!-- END:name -->`, nor `INDEX.md`, `llms.txt`, `data/builds.csv` or `images/*.svg`. They are generated.

## Updating

1. Change the CSV (or the prose).
2. Run `python3 scripts/build.py` to regenerate tables, images, the index and `data/builds.csv`.
3. Run `python3 scripts/check.py`. It fails if generated files are stale, if a machine in a design would be over capacity, if a number in the prose or in `guide/index.html` disagrees with `data/`, if front matter is missing, or if a link is broken. Fix what it names, then run both again.
4. Add a dated entry to `CHANGELOG.md`.

Both scripts use only the Python standard library.

## Rules for statements

- **Never mark something verified without a result.** `status` text uses these terms: `wiki-derived` (from the source report), `player-confirmed` (the player saw it in the game), `simulated`, `untested`. Only the player's report from the game can move something to `player-confirmed`. When a test from `docs/01-checklist-first-modules.md` passes or fails, record it in `reports/verification-status.md`, the file's `status`, and `CHANGELOG.md` with the date and game version.
- Do not guess game facts. If a number is unknown (belt meters, silo capacity, Mk 8 rate), say it is unknown.
- Do not slow production to fix a problem. The design goal is every machine at full capacity, output limited by dust. A machine below 100% is spare capacity.
- Decimal rates (3.3, 6.7, 13.3 per minute) are long-run averages over whole items.
- Belts are rated in **items** per minute. Dust, sand and gravel weigh 1 kg per item; stone blocks, glass, panels and Refined Stone weigh 2 kg.
- All costs are **Standard** difficulty (2x the Relaxed prices in the source report).
- Terms: the game says Splitter and Merger; this repo also says divider and unifier.

## Adding a module

Add its rows to `data/modules.csv`, `data/module-machines.csv` and `data/build-defs.csv`; add a doc under `docs/` with front matter; add a capacity entry in `scripts/model.py` (`capacity_report`) so `check.py` verifies it; run build and check.
