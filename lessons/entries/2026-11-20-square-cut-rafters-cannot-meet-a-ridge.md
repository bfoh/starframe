---
title: Square-cut rafters cannot meet a ridge
date: 2026-11-20
discipline: modeling
cause_status: verified
production: 
---
**Symptom:** Rafters ran into the ridge beam; shortened square-cut rafters left a 71 mm wedge gap

**Cause (verified):** A square end against a vertical face leaves a gap of about depth x sin(pitch)

**Fix:** Plumb-cut rafters (vertical ends) built in a local frame along the rafter so the grain follows it

**Check that now catches it:** blender_test_geometry: no vertex inside the ridge, gap <= 3 mm, closed solids

**Evidence:** 20 Nov 2026
