---
title: "Verification status of every claim"
topic: validation
tags: [verified, untested, open]
status: "living document"
---

# Verification status

How much each claim in this repository can be trusted.

| Claim | Status | Source |
|---|---|---|
| Machine recipes, cycles and power (table in the source report) | Wiki-derived. The player checked the Furnace and said the numbers are consistent | player |
| Standard prices for machines, dividers, silo, solar | **Read from the game** by the player | player |
| Standard price = 2x Relaxed | Matches the report | recomputed |
| Mk 5 belt = 180 items/min | Player's belt; matches report | player |
| Dividers rotate round-robin, skip full or disconnected outputs, wait when all are full | **Confirmed in the game** | player |
| Pressure Chamber takes up to 5 kg per batch; Press input buffer 12 kg per input | Stated by the player | player |
| Forming Press has 4 input ports, all taking glass | **Untested** | open |
| 3-way splitter does not jam on an empty output | **Untested** (one third-party guide says it can) | open |
| A mixed belt into a two-input machine can deadlock | Not tested; the design avoids it | open |
| Mk 8 = 480 items/min | Report says 480, player thinks about 400. **Verify** | open |
| 1.28x maximum sale multiplier | Report only | open |
| Day 60 min, night 30 min | One wiki page | wikily.gg |
| Solar L = 16 kW, player's grid 2,064 kW, battery 5,100 kWh | Player's readout. The old per-panel battery no longer exists in the player's version | player |
| All rates, machine counts, kW and $ totals in the guide | Recomputed independently and match | review |
| Modules do not deadlock; a failed machine stays inside its module | **Simulated**, not tested in the game | review |
| Belt diagrams are connected and every crossing has a hop | Parsed from the SVG | review |

**Overall:** the design is arithmetically consistent and simulated. It has not been built in the game. Use the checklist to confirm it one module at a time and record any difference.
