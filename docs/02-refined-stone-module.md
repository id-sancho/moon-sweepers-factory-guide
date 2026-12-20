---
title: "Refined Stone module (60 dust/min)"
topic: module
tags: [refined-stone, module, wiring, S2, S3]
status: "designed and simulated, untested in game"
---

# Refined Stone module (60 dust/min)

**In:** 60 dust/min. **Out:** 30 Refined Stone items/min (60 kg/min). **Base value:** about $720/min. **Power:** 179 kW. **Cost (Standard):** about $43,000 + $150 of dividers.

Refined Stone is 1 kg per kg of dust, so dust is the limit: 180 dust/min can make at most 180 kg/min.

## Machines

| Machine | Count | Load | Notes |
|---|---:|---|---|
| Pressure Chamber | 2 | 15 of 25 kg/min | spare capacity, not a throttle |
| Stone Press | 3 | 100% | 10 dust + 10 sand per minute each |
| Crusher, gravel mode | 3 | 100% | joined 1:1 to a Press |
| Crusher, refined mode | 4 | 100% | 15 gravel/min each |
| Splitters | 5x `S2`, 2x `S3` | | `S2-A`, `S2-E`, `S2-F`, `S2-G`, `S2-H`; `S3-B`, `S3-C` |
| Mergers | `2→1`, `3→1`, `4→1` | | `4→1` may be three `2→1` |

## Flow (per minute)

```
dust 60 -> S2-A -> 30 -> S3-C -> 10 dust to each of Press 1,2,3
                 -> 30 -> S2-F -> 15 dust to each Chamber
Chambers -> 2->1 -> 30 sand -> S3-B -> 10 sand to each Press
Press (10 blocks/min = 20 kg) -> its own gravel Crusher -> 20 gravel
3 x 20 gravel -> 3->1 -> 60 -> S2-E -> 30 -> S2-G -> 15 each to R1, R2
                                     -> 30 -> S2-H -> 15 each to R3, R4
R1..R4: 7.5 Refined Stone items/min each -> 4->1 -> 30 items/min (60 kg)
```

## Crossings

Two dust belts (the ones to Presses 2 and 3) cross sand belts at three points in total. Use bridges or hops; nothing else crosses.

## Why every machine runs at 100%

60 dust/min is the smallest module where every Refined machine is full: 3 Presses at 20 kg/min, 3 gravel Crushers at 20 kg/min, 4 refine Crushers at 15 kg/min. The two Chambers run at 60% because they only produce the sand the Presses ask for.

## Test

Run 10 minutes: 30 items/min. Unplug one refine Crusher: about 22.5 items/min, no jam. See [`01-checklist-first-modules.md`](01-checklist-first-modules.md).
