---
title: "Glossary and notation"
topic: glossary
tags: [splitter, divider, unifier, merger, S2, S3, module, trunk]
status: "project convention"
source: "this project"
---

# Glossary and notation

| Term | Meaning |
|---|---|
| Splitter / divider | One input, two (`S2`) or three (`S3`) outputs. Round-robin; skips an output that is full or disconnected (confirmed by the player). |
| Merger / unifier | Two or three inputs, one output: `2→1`, `3→1`, `4→1`. |
| Dynamic splitter / merger | Adds item filtering. Not needed here (see `reports/dividers-research.md`). |
| Module | A repeatable build sized for **60 dust/min** input. |
| Half | The glass module's 30 dust/min sub-build. A glass module is two halves. |
| Trunk | The main dust belt that feeds the modules through a chain of `S2` taps. |
| Item vs kg | Belts are rated in items per minute. Dust, sand, gravel = 1 kg per item. Stone, glass, panels, Refined Stone = 2 kg per item. |
| Mk 5 | The 180 items/min belt tier. |
| Standard | The player's difficulty: prices are 2x Relaxed. |
| Hop | A bridge where one belt crosses another. |
| Head-of-line blocking | A stuck item at the front of a belt blocks the items behind it (risk on mixed belts; untested). |
| Dust-limited | Output is set by dust supply, not machine speed. Panels = dust / 3; Refined kg = dust kg. |
| "Rated" | Full-power figure; real draw may be lower. |
