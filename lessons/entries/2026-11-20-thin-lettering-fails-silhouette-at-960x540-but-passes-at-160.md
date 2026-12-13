---
title: Thin lettering fails silhouette at 960x540 but passes at 1600x900
date: 2026-11-20
discipline: qc
cause_status: verified
production: bench_homemade
---
**Symptom:** Same final frame: letters IoU 0.977 at 960x540 vs 0.984 at 1600x900; reel 0.978 vs 0.990

**Cause (verified):** Strokes of PRODUCTIONS are a few pixels wide at 960 px; anti-aliased edges are a large share of the area, so IoU drops without any geometry change

**Fix:** Demos render the final mask at 1600x900 (below the 1920x1080 gate) and compare with trace_ref.py at the same size

**Check that now catches it:** silhouette_compare at both sizes on c1 v2 and c4 v1

**Evidence:** productions/bench_homemade/stages/motion/c1_letter_arrival_v2/qc_silhouette_1600.md, qc_silhouette_960_vs_raster.md
