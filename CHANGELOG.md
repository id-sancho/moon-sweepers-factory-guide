# Changelog

Dated history. Game version in brackets. **Nothing in this repository has been tested in the game yet.**

## 2026-12-19 [Moon Sweepers 1.1.1]

- Published the repository. Added the MIT license and an unofficial-fan-project notice to the README.
- Added `data/` as the source of truth, `scripts/model.py`, `scripts/build.py` and `scripts/check.py`. Tables, `data/builds.csv`, the index and the images are generated; `check.py` verifies prose and `guide/index.html` against the data.
- Added `images/`: overview pictures of the Refined Stone module, the Glass Panel module and the three-module Mk 5 trunk, shown in the README.
- Added `AGENTS.md` (retrieval and update rules), `INDEX.md` and `llms.txt`.
- Split the source report into `reference/` files, one topic per file, with front matter on every document.
- Added the checklist for building the first modules and the module, scaling, power and no-jam docs.
- Costs moved from Relaxed to the player's Standard prices; power section added for the player's grid (2,064 kW, 5,100 kWh).
- Independent review: arithmetic, diagrams and belt simulation found no deadlocks; fixed one wrong diagram caption, one stale phrase and five stray labels; added the divider-chain trunk layout.

### Open in-game tests

3-way splitter with a blocked output; Forming Press ports; divider behaviour when the target belt is backed up; Mk 8 belt rate; one module run for 10 minutes (expect 30 Refined Stone items/min or 20 panels/min); night length (wiki says 30 minutes).
