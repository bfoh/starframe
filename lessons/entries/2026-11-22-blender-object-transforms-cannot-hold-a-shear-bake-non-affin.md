---
title: Blender object transforms cannot hold a shear: bake non-affine-in-LRS layout transforms into the mesh
date: 2026-11-22
discipline: modeling
cause_status: verified
production: tipsy_proof03
---
**Symptom:** First Proof 03 hero render: T and I leaned about 7 degrees although the layout matrix kept verticals vertical.

**Cause (verified):** matrix_world is decomposed into location/rotation/scale; the shear component of the layout matrix is silently lost.

**Fix:** Evaluate the mesh, transform it into reference world, clear custom split normals, apply the layout transform to the vertices, set matrix_world to identity (p03_scene.py).

**Check that now catches it:** Hero ID render vs projected target: SIL-IOU 0.9972, stems upright (re-render 22 Nov 2026).

**Evidence:** productions/tipsy_proof03/scripts/p03_scene.py; stages/wb/test_hero_A vs test_hero_A_wb_clay
