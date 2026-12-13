---
title: A letter-shape IoU does not see letters that breathe: measure outline drift in pixels
date: 2026-11-22
discipline: qc
cause_status: verified
production: tipsy_hybrid01
---
**Symptom:** hybrid_qc HQ-IDENTITY (Otsu-IoU ratio) PASSED a simulated plate whose TIPSY letters breathe by 2.5 px (min ratio 0.9895) and WARNED on an exact composite (0.935 at frame 1)

**Cause (verified):** IoU of 30-40 px strokes changes by < 2 % for a 2.5 px wobble, and the Otsu threshold depends on the pixels around the letters, so an exact identity on a regraded plate changed the score

**Fix:** HQ-IDENTITY now measures outline drift: strongest luma step along the outline normals (+-3.5 px, sub-pixel centroid), generated minus Blender, median per 16 px cell, worst-frame p95 <= 0.5 px PASS / <= 1.0 WARN; the IoU ratio is kept as HQ-IDENTITY-IOU (information only). Whitened phase correlation was tried first and gave 14 px false drift on a noisy plate

**Check that now catches it:** test_pipeline.py test_identity_sliding_fails (2 px slide -> 2.03 px FAIL), test_composite_restores_exact_identity (noisy plate, exact identity -> 0.38 px PASS); real frames: qc/hybrid_sim_plate_v2.md FAIL 4.6 px

**Evidence:** 22 Nov 2026, tipsy_hybrid01 simulated-plate rehearsal
