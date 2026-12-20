---
title: "Dynamic splitters and mergers: what is known"
topic: research
tags: [dynamic-splitter, dynamic-merger, filter]
status: "third-party sources, mostly not found"
---

# Dynamic splitters and mergers: what is known

Question: are the dynamic dividers and unifiers useful for this plan? Sources are third-party sites, not official ones.

## Naming

The game calls them **Splitter** and **Merger** (2-way and 3-way). The dynamic versions come from the "Dynamic junctions" research (Stone tab). 3-way versions come from "Three-way junctions" (Sand tab). Plain Splitter and Merger cost $5 on Relaxed. (https://wikily.gg/moon-sweepers/machines, https://wikily.gg/moon-sweepers/research)

## What is documented

- **Filtering exists**: "Filter items at splitter outputs and merger inputs" (research text). A guide says to press E at a dynamic splitter to choose which items go to each output. (https://outputlag.com/guides/moon-sweepers-guide/)
- A tracker says "The merger alternates between its inputs" for the plain merger (patch 1.0.4). (https://moonsweepers.tools/en/game/updates/)
- A guide says standard and dynamic 3-way splitters can send an item down an empty output, which jams the belt. Not confirmed. (outputlag guide above)
- Update 1.1.1 lets splitters and mergers hang from raised belts without a support. (https://wikily.gg/moon-sweepers/patches/moon-sweepers-1-1-1-patch)

## Not found

Priorities, ratios, overflow or "everything else" outputs, what a filtered output does when full, whether a stuck item blocks the items behind it, throughput limits, input priority on the merger.

## Verdict

Not needed. A filter does nothing when every belt carries one item, and every belt in this guide does. Use them only to take a product off a shared belt, or as a filtered "only this goes to the silo" output. Research Dynamic junctions only if you want a mixed final belt.

## Player-confirmed behaviour of the plain dividers

Round-robin, skipping full or disconnected outputs, waiting when all are full (see [`verification-status.md`](verification-status.md)).

## Test in the game

1. Does the filter UI have an "other" or overflow option?
2. Put a mixed belt through a dynamic splitter whose target output is full: does it block the whole belt?
3. Dynamic merger with a blocked output: does it stall one input or both?
4. Measure real throughput at each belt tier.
5. Does a 3-way splitter with an empty output jam?
