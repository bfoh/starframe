---
title: Outline smoothing can tighten a designed corner below the bevel inset and the cap fill then fills the bays
date: 2026-11-22
discipline: modeling
cause_status: verified
production: tipsy_hybrid01
---
**Symptom:** H03 A smoothed alternative (C2_smooth_v1): the S rendered with its bays filled (ID identity IoU vs master 0.889 in C; A 0.953) although the 2D proposal measured IoU 0.9975 and 0 self-intersections

**Cause (verified):** the spline re-fit tightened two engineered S corners to a 0.563 m radius, below the 0.6 m bevel inset; solid_rim's mitred inset ring crossed itself at 2 points and bmesh triangle_fill filled the wrong region. Reproduced by inset_crossings() on v1 (2 crossings) vs master (0)

**Fix:** smooth_outlines.py --keep-corners-h 0.05 keeps the master's own vertices in its engineered corners (local radius < 0.05 H); proposal C2_smooth_v2 has 0 inset crossings on P and S; v1 renders marked INVALID

**Check that now catches it:** smooth_outlines.py reports bevel_inset_crossings master/smooth per outline; a proposal is valid only with 0; then render an ID pass and compare identity IoU vs master before any look-dev

**Evidence:** productions/tipsy_hybrid01/hero/qc/H03_C_master_vs_smooth_diff.png; geometry/C2_smooth_v2/smoothing_report.json
