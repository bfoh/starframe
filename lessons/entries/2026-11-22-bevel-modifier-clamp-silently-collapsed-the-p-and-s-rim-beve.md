---
title: Bevel modifier clamp silently collapsed the P and S rim bevels while mesh_integrity passed
date: 2026-11-22
discipline: qc
cause_status: verified
production: tipsy_proof02
---
**Symptom:** Lit scouts: T, I, Y had a 0.6 m rounded rim, P had 4 mm and S 0 mm; the S front looked chrome-flat. mesh_integrity reported PASS (manifold, no self-intersection).

**Cause (verified):** Blender's Bevel modifier with clamp overlap limits the bevel to the shortest adjacent edge; densely traced curves (65-282 points) have very short edges, so the clamp reduced the width to near zero. Without the clamp the same outlines self-intersected (123 / 753 pairs). Reproduced by measuring bevel width per letter (scratchpad diag_bw.py).

**Fix:** Engineer curved outlines first (engineer_outlines.py: morphological rounding to radius >= 1.2 x bevel, sub-pixel re-trace, uniform 0.01 H edges; IoU 0.992) and build the rim bevel explicitly (p02_scene.solid_rim: mitred inset rings, custom normals). Straight glyphs: n-gon prisms.

**Check that now catches it:** Measure bevel width per letter (ring inset distance), not only manifold/intersection; all five letters 0.6 m in stages/scout/geom_test (v5).

**Evidence:** productions/tipsy_proof02/stages/scout/geom_test_v4_PS_bevel_collapsed vs geom_test
