---
title: Scattered filler round a structured layout hides the structure, and the zone kept clear for the hero reads as a black card
date: 2026-12-04
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF B v04 render 1: 72 ring blades (6 rings framing the far M) plus 60 small blades scattered outside the rings. The zero-context critic saw a dense field with no readable rings (f111-144) and a black rectangle round the far M that it took for a backing card (f88-156).

**Cause (verified):** VERIFIED by a split render of f125 and f136 (rings only / scattered only): the scattered blades made the density, and the axis-aligned box they were kept out of (the corridor to the far M) showed as a dark rectangle once everything round it was filled. With the rings alone the rings read as rings round a clear pocket.

**Fix:** Render 2: rings only (72 blades), rings every 1.1 m instead of 1.3 m to keep the rhythm. Mid-corridor lit share fell from 58-63 % to 30-45 % (v03 88-92 %); the critic's rectangle has no source left.

**Check that now catches it:** When a layout is meant to read as a structure (rings, rows, a path), render one still with the structure only and one with the filler only before the full render; and make any clearance zone follow the hero's own shape, never an axis-aligned box.

**Evidence:** productions/micaf_ident01/stages/blocking/B_v04/render1/qc/critic_checks/split_sheet.png; render1/review/critic_1.md; qc/v04_aims.json
