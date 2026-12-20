---
title: "Glass Panel module (60 dust/min)"
topic: module
tags: [glass-panel, module, wiring, furnace, forming-press]
status: "designed and simulated, untested in game"
---

# Glass Panel module (60 dust/min)

**In:** 60 dust/min. **Out:** 20 Glass Panels/min. **Power:** 346 kW. **Cost (Standard):** about $112,000 + $150 of dividers. The module is **two identical 30-dust halves** with an `S2` in front and a `2→1` behind.

A panel costs 3 dust: 1 dust is the sand in the glass, and 2 dust become the stone block. So output = dust ÷ 3.

## One half (30 dust/min in, 10 panels/min out, 173 kW)

Cost (Standard): $56,000 per half.

| Machine | Count | Load |
|---|---:|---|
| Pressure Chamber | 2 | 10 of 25 kg/min |
| Stone Press | 1 | 100% (10 dust + 10 sand/min) |
| Furnace | 2 | about 83%: 5 kg sand + 10 kg stone per minute each |
| Forming Press | 3 | about 83%: 3.3 glass items/min each |
| Splitters / mergers | `S3-A`, `S2-D`, `S2-F`, `S3-G`; `2→1`, `3→1` | |

## Flow (per minute)

```
dust 30 -> S3-A -> 10 -> Stone Press (dust input)
                -> 10 -> Chamber 1 -> Stone Press (sand input)
                -> 10 -> Chamber 2 -> S2-D -> 5 kg sand to each Furnace
Stone Press -> 10 blocks (20 kg) -> S2-F -> 5 blocks (10 kg) to each Furnace
Furnace 1 and 2: 5 glass items (10 kg) each -> 2->1 -> 10 -> S3-G
S3-G -> 3.3 glass/min to each of 3 Forming Presses
Forming Presses -> 3->1 -> 10 panels/min -> research silo
```

The furnace recipe is **1 kg sand + 2 kg stone = 2 kg glass**, so each Furnace takes 2 kg of stone per kg of sand. Labels in the guide are in kilograms for this reason.

## Crossings

One hop: the Furnace 1 sand belt crosses the Furnace 2 stone belt.

## Decimals

3.3, 13.3 and 6.7 per minute are **averages over whole items**: machines take whole items, so a given minute may bring one more or one less.

## Module (two halves)

`S2` in front splits 60 into 30 + 30. A `2→1` merges the two panel belts. Six Forming Presses, 4 Furnaces, 2 Presses, 4 Chambers. Output: 20 panels/min.

## Test

Run a half for 10 minutes: 10 panels/min. Remove one Furnace: 6/min. Remove one Forming Press: 8/min. No jam in either case.
