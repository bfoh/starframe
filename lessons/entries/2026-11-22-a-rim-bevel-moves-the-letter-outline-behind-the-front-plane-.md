---
title: A rim bevel moves the letter outline behind the front plane: project the target there
date: 2026-11-22
discipline: identity
cause_status: verified
production: tipsy_hybrid01
---
**Symptom:** TIPSY hybrid H01 lock-up silhouette scored IoU 0.944 against the C2 word_mask.png and 0.9605 against the C2 outlines projected at the front plane (y = 0), though the geometry was right

**Cause (verified):** with the front rim bevel (0.6 m at H 20 m) the front cap is inset and the full outline sits at the bevel's back edge, 0.6 m behind; off-centre letters then project their outline toward the frame centre by d/D (0.44 % at 135 m). Also: the raw raster mask differs from the engineered outline (P, S IoU 0.992), and a fixed ID threshold made high-numbered letters ~1 px fat

**Fix:** project the authoritative outline polygons through the actual camera at the bevel depth (scripts/project_target.py + raster_target.py) and threshold ID masks at 50 % of each region's own value (build_kit.half_coverage)

**Check that now catches it:** productions/tipsy_hybrid01/qc/sil_target_56mm_d0.6.md: IoU 0.9922, boundary p95 0.33 % PASS; d0.0 gives 0.9605 FAIL with the same render

**Evidence:** 22 Nov 2026, tipsy_hybrid01 kit QC
