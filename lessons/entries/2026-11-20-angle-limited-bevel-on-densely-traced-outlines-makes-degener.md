---
title: Angle-limited bevel on densely traced outlines makes degenerate, doubled and intersecting faces
date: 2026-11-20
discipline: modeling
cause_status: verified
production: bench_homemade
---
**Symptom:** mesh_integrity failed 13 of 26 HOME MADE glyphs (letter benchmark c1 v1): 81 degenerate faces, 10 doubled vertices, 55 self-intersecting face pairs on 12 glyphs

**Cause (verified):** The trace samples curves at 0.6-1 mm per edge on a 1 m logo. A 4 mm Bevel modifier limited by ANGLE 30 deg also bevels every sharp vertical corner edge, and clamp overlap collapses those bevels on the short edges. Raw extrusions had 0/0/0; the same meshes with modifiers had all three defects (A/B, 20 Nov 2026)

**Fix:** emblem_builder.solid(rim_only=True, clean=True): bevel weight only on the front/back rim edges, apply, merge vertices < 0.5 % of bevel width, dissolve degenerate. logo_to_3d.build bevel = min(0.4 % H, 0.25 x stroke width). Result: 0 degenerate, 0 doubled; self-intersections remain on 5 glyphs (2-9 cap/bevel pairs, faces 0.2-7 mm2, cause not verified)

**Check that now catches it:** mesh_integrity on all glyphs of a traced logo after logo_to_3d.build; blender_test_geometry and blender_test_lockup_geometry still pass

**Evidence:** productions/bench_homemade/stages/motion/c1_letter_arrival_v1/mesh_integrity.json; c1_letter_arrival_v2/mesh_integrity.json
