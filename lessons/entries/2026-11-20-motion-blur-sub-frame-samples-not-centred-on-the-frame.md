---
title: Motion-blur sub-frame samples not centred on the frame
date: 2026-11-20
discipline: render
cause_status: suspected
production: 
---
**Symptom:** Ghost copies of fast strips visible in HOME MADE review strips

**Cause (suspected):** Multi-render blur sampled at -0.25, -0.083, +0.083 frame: asymmetric, copies about 0.85 cells apart at peak speed

**Fix:** Centre the shutter samples on the frame (or use Cycles motion blur on cut-aware keys) and compare strips

**Check that now catches it:** Every-frame strips at peak speed: no discrete copies

**Evidence:** case_studies/homemade-projector-transition.md
