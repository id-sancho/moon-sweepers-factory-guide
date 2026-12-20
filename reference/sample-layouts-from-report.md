---
title: "The source report's sample layouts and build advice"
topic: layouts
tags: [layout, starter, balanced, refined, glass, build-order]
status: "theoretical, wiki-derived; superseded by the modules in docs/"
source: "source report (wikily.gg and Steam pages), 2026-12"
---

# The source report's sample layouts

**Question answered:** what layouts did the original report suggest, and what general advice did it give.

Theoretical steady-state figures from recipes and base prices. Machine cost is on Relaxed (double it for Standard), excluding power, belts, storage and unlocks.

| Layout | Machines | Dust/min | Output | Base gross/min | Rated load | Relaxed cost |
|---|---|---:|---|---:|---:|---:|
| Starter Moon Stone | 1 Chamber, 2 Presses | 40 | 40 kg stone | $280 | 46 kW | $2,500 |
| Balanced Moon Stone | 2 Chambers, 5 Presses | 100 | 100 kg stone | $700 | 110 kW | $6,000 |
| Starter Refined | 1 Chamber, 1 Press, 2 Crushers | 15 to 20 | 15 kg refined | $180 + gravel | 58 kW | $6,500 |
| Scaled Refined | 1 Chamber, 2 Presses, 5 Crushers | 40 | 40 kg refined | $480 | 121 kW | $15,000 |
| Glass Panels | 1 Chamber, 2 Presses, 2 Furnaces, 3 Forming Presses | 36 | 12 panels/min | $312 | 181 kW | $28,500 |

## General advice in the report

- Upgrade the raw-dust trunk before the finished-product belt: balanced stone needs 100 dust items/min but outputs only 50 blocks/min.
- Give excess gravel somewhere to go (one gravel Crusher makes 20 kg/min, a refining Crusher takes 15).
- The glass line's sand is used twice: directly in the Furnace and to make the stone. 12 panels/min needs 24 of the Chamber's 25 kg/min.
- Use filters at shared junctions and keep an overflow route. Do not merge busy lanes into one belt unless it carries their combined count.
- Check power at night: kW sizes generation, kWh sizes the battery. 110 kW for six minutes needs 11 kWh.
- Build order: one dust feed, one Chamber and two Presses, sell the stone; then Refined Stone for cash; in Grind add glass when unlocked. Expand only after you know what limits the line: dust supply, belt throughput, machine capacity, power or the selling intake.

**What replaced it:** the jam-checked 60 dust/min modules in `docs/02-refined-stone-module.md` and `docs/03-glass-panel-module.md`.
