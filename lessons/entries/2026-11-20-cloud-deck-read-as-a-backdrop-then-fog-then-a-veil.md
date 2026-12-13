---
title: Cloud deck read as a backdrop, then fog, then a veil
date: 2026-11-20
discipline: lighting-vfx
cause_status: verified
production: 
---
**Symptom:** From below the deck looked like a flat backdrop or an even fog floor

**Cause (verified):** Noise statistics against the coverage threshold made density uniform; the volume step-rate hypothesis was tested and refuted

**Fix:** Taper density with height (taper 0.25), coverage 0.48 rising to 0.60, edge 0.08, base fade over the bottom 15 %

**Check that now catches it:** Blocking render of the ascent read below / inside / above at normal speed

**Evidence:** demo_cloud_progression, 20 Nov 2026
