---
title: Fog Glow does not scale with render size in Blender 3.6: a 1080p render of a 320 blocking loses most of the halo
date: 2026-12-04
discipline: render
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF v14 rendered at 1920x1080 with identical settings: the tear (f20-40) far darker than the 320x180 blocking (f31 mean luma 5.9 vs 15.8, lit area 3.7 % vs 10.8 %); resolve bloom and glint glow tighter; MEDIA-FREEZE over the glint hold

**Cause (verified):** The compositor Fog Glow (size 7, quality MEDIUM) spreads over a fixed number of pixels, not a share of the image. Glow off, 320 and 1080 match (mean |d| 0.45); glow on, it adds +12.1 luma at 320 but +2.7 at 1080. The script comment ('size is relative to the image', 3.6 manual) was never tested.

**Fix:** Before any size change, render one glow-heavy frame at both sizes with glow on and off. To keep a blocking's look at a larger size, compute the glow at the blocking's scale (scale down, Glare, scale up, add) or raise size (size 9 at 1080 closes about half: f31 |d| 9.4 -> 4.1). Any change of glow is a look change for the Director.

**Check that now catches it:** productions/micaf_ident01/stages/final/v14_1080/diag_glare/glow_test_f31.txt; review/glow_f31_v14_vs_1080_size7_size9.png

**Evidence:** MICAF ident 01 1080p render, 4 Dec 2026
