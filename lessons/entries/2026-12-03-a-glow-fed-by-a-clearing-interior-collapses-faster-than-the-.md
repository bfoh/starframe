---
title: A glow fed by a clearing interior collapses faster than the clearing: measure the halo, not the key
date: 2026-12-03
discipline: animation
cause_status: verified
production: micaf_ident01
---
**Symptom:** v10 render 2: both critics read the cut's white and glow going out in about 2 frames at f103-105 ('a blink'), although the interior's iris cleared over 6 frames (f101-107)

**Cause (verified):** The Fog Glow above the mark is fed by the interior's white near the top edge, which the iris (cleared from the centroid outward) reaches last and removes over 2 frames: halo luma 86.6 -> 62.3 -> 39.0 (f103-105)

**Fix:** Continue the iris more slowly after the fixed frame (cubic Hermite from f103's value and a gentler slope to 1 at f111, IRIS_A_V10) and hold the interior's strength until it is done: halo 86.6 -> 80.2 -> 58.1 -> 44.9 -> 40.1 (f103-107); mark-box change at f104 8.7 -> 5.2

**Check that now catches it:** Plot the mean luma of the glow region and the per-frame change inside the mark's box, every frame, before and after; the largest one-frame step should not exceed the act's own pace

**Evidence:** productions/micaf_ident01/stages/blocking/v10/diag/p8 vs render2/frames
