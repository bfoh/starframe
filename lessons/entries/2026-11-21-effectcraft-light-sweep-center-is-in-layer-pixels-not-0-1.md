---
title: EffectCraft Light Sweep center is in layer pixels, not 0-1
date: 2026-11-21
discipline: render
cause_status: verified
production: 
---
**Symptom:** Recipe R01/R04 v1: the sweep only grazed a corner

**Cause (verified):** ec.generate.cclightsweep center expects pixels; [0.5,0.5] is the top-left corner (probe: [480,270] = mid-frame)

**Fix:** Key pixel values; for text, precompose to a comp-size layer first

**Check that now catches it:** render_frame probe: brightest column follows center x

**Evidence:** sandbox/effectcraft/recipes/_probe
