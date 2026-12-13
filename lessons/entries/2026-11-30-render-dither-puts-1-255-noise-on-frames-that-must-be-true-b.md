---
title: Render dither puts 1/255 noise on frames that must be true black
date: 2026-11-30
discipline: render
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF blocking: f1 and f360 measured max code value 1 instead of 0 although nothing in the scene emits

**Cause (verified):** Blender's render dither (scene.render.dither_intensity, default 1.0) adds noise to the 8-bit output, so a black frame is not 0

**Fix:** set scene.render.dither_intensity = 0 for idents that open or close on true black; keep it only where banding shows in gradients

**Check that now catches it:** max code value of the first and last frame == 0 (PLAN-BLACK-FIRST / -LAST in productions/micaf_ident01/scripts/plan_qc.py)

**Evidence:** productions/micaf_ident01 blocking v01, 30 Nov 2026
