---
title: "Why the designs should not jam"
topic: rules
tags: [jam, deadlock, divider, single-item-belt]
status: "simulated; some points untested"
---

# Why the designs should not jam

1. **Single-item belts everywhere.** Dust, sand, Moon Stone blocks, gravel, Lunar Glass, panels and Refined Stone each have their own belt. A mixed belt into a two-input machine (Press or Furnace) can deadlock if the front item is not the one the machine needs next. Mixing is safe only on the final belt into the selling intake. (Head-of-line blocking is untested in the game.)
2. **Dividers skip full outputs.** Confirmed by the player on their own game: dividers rotate round-robin and skip any output that is full or disconnected, resuming when it frees up. If every output is full, the divider waits.
3. **A Chamber only outputs what it receives.** It cannot flood a Press; it backs up. A Press has a 12 kg input buffer per input, which absorbs a Chamber's 5 kg batches.
4. **Dust is the limit, not machines.** Machines running below 100% are spare capacity. Output is set by dust: panels = dust / 3, Refined kg = dust kg.
5. **A failure stays inside its module.** Removing one machine lowers that module's output; it does not stop the others.
6. **Every split is exact or overflow-safe.** Splits in the modules are 2-way and 3-way with exact ratios. The full-rate block uses overflow trees where ratios are uneven.

## If a 3-way splitter turns out to jam

Replace each `S3` with two `S2` in a chain. A chain of two `S2` splits 1/2, 1/4, 1/4 when every output is free, not 1/3 each. It still delivers the right totals at full load, because an output that is full passes its share to the others, but each branch then reaches its rate only once its buffers fill. This is the same behaviour that made the full-rate block slow to warm up. Test one module before copying it.

## Dynamic splitters and mergers

They add filtering only. With single-item belts they do nothing. See [`../reports/dividers-research.md`](../reports/dividers-research.md).
