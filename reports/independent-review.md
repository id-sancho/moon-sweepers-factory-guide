---
title: "Independent review and simulation results"
topic: validation
tags: [review, simulation, deadlock]
status: "simulation assumptions apply"
---

# Independent review of the design

An independent reviewer recomputed the recipes, simulated the belt networks (round-robin dividers that skip full outputs, single-item belts, belt buffer 6, machine buffers, Chamber batches of 5 kg) and parsed the diagram paths. Scripts were run in a scratch folder and are not part of this repository. All results depend on those assumptions.

## Verdict

Keep the 60-dust modules. The arithmetic holds, the diagrams are connected correctly, and the simulation found no deadlocks. One change: feed the modules with a chain of 2-way dividers (done in [`../docs/04-scaling-trunk-and-upgrades.md`](../docs/04-scaling-trunk-and-upgrades.md)), and add a spare Refined Stone module at the end of the chain.

## Maxima (match the guide)

- Refined Stone: 1 kg per kg of dust. 180 dust/min gives 180 kg/min (90 blocks).
- Glass: 3 dust per panel. 180 dust/min gives 60 panels/min.
- At 100%: 9 Presses and 9 gravel Crushers, 12 refine Crushers, 3.6 Chambers (guide uses 6 at 60%). For glass: 6 Presses, 10 Furnaces, 15 Forming Presses, 4.8 Chambers (guide uses 5 at 96%).

## Simulation

| Case | Result |
|---|---|
| Refined module at 60 dust | 30.00 blocks/min; unchanged with Mk 2 internal belts or buffers 2, 6, 8 |
| With +/-3% machine jitter, 3 modules | 89.9 |
| 50% dust | 15.0. With 180 dust into one module: 30.0 |
| One refine Crusher removed | 22.5. One gravel Crusher or Press: 20. One Chamber: 25 |
| 3 modules on a 180 trunk | 90.0. One dead module leaves 60 |
| Glass half | 10 panels/min; module 20.0; at 50% dust 5 |
| Glass half, one Furnace removed | 6. One Forming Press: 8 |
| Full block | 60 only after about 35 minutes of warm-up; steady 48.8 at 150 dust; 54 without a Furnace |
| Mixed trunk (glass + 2 Refined) | 20 panels and 59.7 blocks; if the panel line backs up, only 120 of 180 dust is used |
| Daisy chain of `S2` taps, 3 modules at 180 | 89.9 |

## Corrections found and applied

- The Refined diagram caption said three dust belts cross sand belts. Only two do (to Presses 2 and 3), with three hops in total.
- A stale phrase in the parts table.
- Five labels sat away from their belts; they were moved.
- Port positions were not marked in the diagrams; the guide now says upper input = dust or stone, lower input = sand.

## Still open

Divider skip-full behaviour when the target belt (not a machine buffer) backs up; Chamber batch behaviour; crusher mode switching; Forming Press ports; belts at exactly rated rate; sale prices. Collector belts at the minimum tier run at exactly rated capacity, so use one tier higher.
