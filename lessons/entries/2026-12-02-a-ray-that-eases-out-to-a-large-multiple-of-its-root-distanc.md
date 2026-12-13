---
title: A ray that eases out to a large multiple of its root distance reaches the frame's edge on its first frame and reads as switched on
date: 2026-12-02
discipline: animation
cause_status: verified
production: micaf_ident01
---
**Symptom:** v09 render 2: both zero-context critics saw every strand of the burst appear at full length; the gold strand was lit 0.88 of the way from the M's outline to the frame's edge on its first frame.

**Cause (verified):** Growth = 10-frame quadratic ease-out to a tip at (1 + 5 ease) x the outline's screen distance; the first frame covers 0.19 of the ease, so the tip is already at ~2x, past the bottom edge (the edge is 2.0x the outline's distance for that ray).

**Fix:** Size the reach and the growth time from the frame: measure the edge-to-root ratio of the nearest ray; choose G and grow so the first frame covers <= 1/3 of that ray's visible length (v09 render 3: grow 16, G 3 -> 0.32, 0.66, 0.99 over three frames).

**Check that now catches it:** productions/micaf_ident01/stages/blocking/v09/diag/burst_timing.py on render2 (0.88 first frame) and proof g1 (0.32, 0.66, 0.99).

**Evidence:** productions/micaf_ident01/stages/blocking/v09/V09_DESIGN.md
