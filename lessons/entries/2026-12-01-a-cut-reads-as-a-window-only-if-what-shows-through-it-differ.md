---
title: A cut reads as a window only if what shows through it differs from the surface around it
date: 2026-12-01
discipline: direction
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF blocking v04: the cut's interior cleared onto a lit bar field as designed, yet both zero-context critics saw no window, only a push into a striped surface (f121-146)

**Cause (verified):** The faces shredded into strands of the same slant, colours and density as the bar field at the same time (v03's shred kept), so inside and outside the V matched: mean luma 118-124 vs 100-122, about 80 % lit each, luma spread ratio inside/faces 0.82-1.29

**Fix:** Keep the surface whole (or clearly different) until the camera is through the opening; prove it with the ratio of luma spread inside the opening to that on the surface (>= 2)

**Check that now catches it:** stages/blocking/v04/diag/window_diag_render.py: the same frames with the shred removed and the faces held at 0.8 read as a white-rimmed window (spread ratio 2.15-2.41); the delivered variant matched the frames exactly

**Evidence:** productions/micaf_ident01/stages/blocking/v04/BLOCKING_V04_REPORT.md section 4
