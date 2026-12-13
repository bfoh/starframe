---
title: Resampled trace outlines wobble in gold bevel reflections at close range
date: 2026-11-22
discipline: modeling
cause_status: verified
production: tipsy_hybrid01
---
**Symptom:** H02 A close-up: the S's gold bevel reflection wavers along the curve

**Cause (verified):** the S outline is the 282-point trace resampled to 532 points: 22 % of vertices have zero turn and alternate +-4-6 deg kinks (HF curvature noise 2.69 deg rms); the bevel's normals follow every kink

**Fix:** periodic smoothing spline per outline (smooth_outlines.py, tol 0.0003 H) as a SEPARATE proposal: max deviation 17-19 mm at H 20 m, IoU 0.997-0.998, HF noise 0.3-0.6 deg; the master stays until the Director approves

**Check that now catches it:** smoothing_report.json per-outline deviation and HF noise; A rendered master vs smooth

**Evidence:** productions/tipsy_hybrid01/hero/geometry/C2_smooth_v1/smoothing_report.json
