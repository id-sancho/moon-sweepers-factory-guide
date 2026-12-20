---
title: "Checklist: building the first modules"
topic: checklist
tags: [checklist, build-order, tests, refined, glass]
status: "designed and simulated, untested in game"
---

# Checklist: building the first modules

Work top to bottom. **Do not move on until a step passes.** Every test says what you should see. If a result differs, write it down and see the last section.

Assumptions: Mk 5 belts (180 items/min), Standard prices, dust is plentiful. Dust and sand are 1 kg items. Stone, glass, panels and Refined Stone are 2 kg items.

## 0. Before you place anything

- [ ] **Time one night** in your world. The wiki says a day is 60 real minutes, 30 of them night. Used only for power sizing.
- [ ] **Check power.** Note your generation and the battery level at dusk and at dawn. See [`05-power-and-costs.md`](05-power-and-costs.md).
- [ ] **Check the Forming Press** has four input ports and that they all accept glass. (The design assumes the upper port is dust/stone and the lower one sand on Presses and Furnaces: match this to your machines.)
- [ ] **Divider test (2 minutes).** Feed a 2-way splitter and block one output. Expect: everything goes down the free output, and the blocked output resumes when it frees up.
- [ ] **3-way splitter test.** Leave one output of a 3-way splitter empty or blocked. Expect: the belt keeps moving. One third-party guide claims a 3-way splitter can send an item down an empty output and jam. If yours jams, build every `S3` as `S2` + `S2` (see [`06-why-it-does-not-jam.md`](06-why-it-does-not-jam.md)).
- [ ] **Belt rate.** Confirm your Mk 5 really moves 180 items/min (Mk 8 is 480 in the report but closer to 400 in the player's experience; check it when you get there).

## 1. Module 1: Refined Stone (60 dust in, 30 blocks/min = 60 kg/min out)

Parts: 2 Pressure Chambers, 3 Stone Presses, 7 Crushers (3 gravel mode, 4 refined mode), dividers `S2` x5 and `S3` x2, unifiers `2→1`, `3→1`, `4→1` (or three `2→1`). About $43,000 on Standard plus about $150 of dividers.

Build in stages, one stage at a time, with the dust feed **disconnected** until stage 6.

- [ ] **1. Split dust.** `S2-A` splits the 60 dust into 30 and 30. One 30 goes to `S3-C` (10 to each Press), the other to `S2-F` (15 to each Chamber).
- [ ] **2. Sand.** Chamber 1 and 2 outputs go into a `2→1` (30 sand), then `S3-B` gives 10 sand to each Press. Dust belts to Presses 2 and 3 must cross sand belts: use bridges or hops.
- [ ] **3. Press.** Each Press gets dust on one input and sand on the other (separate ports). Check that each Press has a different belt on each port.
- [ ] **4. Gravel.** Join each Press 1:1 to its own Crusher set to **gravel mode**. Their three outputs go to a `3→1` (60 gravel/min), then `S2-E`, then `S2-G` and `S2-H`, so each of the four refined-mode Crushers gets 15.
- [ ] **5. Refine and collect.** Set the four remaining Crushers to **refined mode**. Merge their outputs with a `4→1` onto the output belt and run it to your selling intake.
- [ ] **6. Connect the dust trunk** and power. Start.

**Pass tests (run 10 minutes):**

- [ ] Output settles at **30 Refined Stone items/min** (60 kg/min).
- [ ] Every Press and Crusher is working (not waiting) and no belt is full except the dust feed.
- [ ] Sand belts move; a Chamber is allowed to show "waiting" briefly, because it only runs at 15 of 25 kg/min.
- [ ] **Unplug one refine Crusher (R4).** Expect: no jam, output falls to about 22.5 blocks/min and recovers when you plug it back in.

## 2. Module 2: Glass half (30 dust in, 10 panels/min out)

Parts: 2 Chambers, 1 Stone Press, 2 Furnaces, 3 Forming Presses, `S3` x2, `S2` x2, `2→1`, `3→1`. About $56,000 on Standard.

- [ ] **1. Split dust.** `S3-A` splits 30 dust into 10 / 10 / 10: one to the Press, one to Chamber 1, one to Chamber 2.
- [ ] **2. Sand.** Chamber 1 goes straight into the Press sand input. Chamber 2 goes to `S2-D`, giving 5 kg sand to each Furnace.
- [ ] **3. Stone.** The Press output goes to `S2-F`, giving 5 blocks (10 kg) to each Furnace. Furnace ratio is **2 kg stone per 1 kg sand**. One belt hop is needed where the Furnace 1 sand belt crosses the Furnace 2 stone belt.
- [ ] **4. Glass.** Both Furnaces go into a `2→1`, then `S3-G`, which gives 3.3 glass/min to each of the three Forming Presses (an average over whole items).
- [ ] **5. Panels.** A `3→1` merges the Forming Press outputs onto a belt to your research silo.

**Pass tests (run 10 minutes):**

- [ ] **10 Glass Panels/min** reach the silo (Furnaces and Forming Presses run at about 83%, which is correct: output is set by dust, not machine speed).
- [ ] No belt is blocked except the dust feed.
- [ ] Remove one Furnace: output falls to about 6/min with no jam.

## 3. Build the second half and make the module

- [ ] Build a second identical half.
- [ ] Put an `S2` in front (60 dust in becomes 30 + 30) and a `2→1` behind (the two panel belts merge).
- [ ] Pass test: **20 panels/min** at 60 dust/min.

## 4. Join the trunk

- [ ] Run your Mk 5 dust trunk past the modules using the **divider chain**: one `S2` tap per module, the last module fed straight from the trunk. See [`04-scaling-trunk-and-upgrades.md`](04-scaling-trunk-and-upgrades.md).
- [ ] **Put a Refined Stone module last.** If the glass line backs up (full silo), its dust is taken by the Refined module instead of being stranded.
- [ ] Keep Refined Stone and glass panels on **separate** collector belts. Mix only at the selling intake if you must.
- [ ] Use a collector belt one tier higher than the minimum (Mk 3 carries exactly 90 blocks/min and Mk 2 exactly 60 panels/min).

## 5. Power check after the first module runs

- [ ] Read the real power draw and compare it with the rated draw (179 kW per Refined module, 346 kW per glass module).
- [ ] Watch the battery at dusk and at dawn for a full day. It should end each night as full as it started.

## 6. If a test fails

Write down: which stage, which machine is waiting, which belt is full, and what the belts upstream and downstream of it carry. Then open an issue (or send me the notes). Jams in this design always show up as a **full belt directly upstream of a waiting machine**, and a machine failure stays inside its own module.
