---
title: SIL-BOUNDARY-P95 cannot pass on a subset under 200 px tall: its distances are whole pixels
date: 2026-11-30
discipline: qc
cause_status: verified
production: micaf_ident01
---
**Symptom:** The MICAF type-only silhouette failed SIL-BOUNDARY-P95 at 1.02 % (1.00 px) at 1600x900 while IoU, precision and recall passed; the full lock-up passed with the same 1.00 px

**Cause (verified):** boundary_stats measures distances between the edge pixels of two BINARY masks, so the smallest non-zero distance is 1 px. Two anti-aliased renders binarised at 0.5 always disagree on more than 5 % of edge pixels, so p95 = 1 px. The rule is 0.5 % of the subset's own height, which is under 1 px for anything under 200 px tall (MICAF type block: 98 px).

**Fix:** Measure small subsets at a pixel density where the tolerance exceeds 1 px: same camera POSITION, longer lens plus lens shift (the centre of projection does not move, so ray_align stays exact), reference from trace_ref with the zoomed --box (pass it as --box=X,... when X is negative).

**Check that now catches it:** MICAF type: 1x 1.00 px = 1.02 % FAIL; 2x 1.00 px = 0.51 % FAIL; 3x 1.00 px = 0.341 % PASS (IoU 0.9814 -> 0.9894 -> 0.9931; Hausdorff 1.00 px at 3x). The px value did not grow with magnification, so the geometry is not the cause.

**Evidence:** productions/micaf_ident01/identity/qc/sil_type_only.md, sil_type_zoom2.md, sil_type_zoom3.md; scripts/id_typezoom.py
