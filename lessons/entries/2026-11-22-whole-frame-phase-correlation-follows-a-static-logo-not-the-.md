---
title: Whole-frame phase correlation follows a static logo, not the camera
date: 2026-11-22
discipline: qc
cause_status: verified
production: tipsy_hybrid01
---
**Symptom:** hybrid_qc HQ-CAMERA passed a generated clip whose background panned at twice the Blender speed (synthetic test, 2 vs 4 px/frame); measured set shift was ~0 for both

**Cause (verified):** a fixed high-contrast identity element (bright letter) dominates a whitened whole-frame phase correlation, so the peak stays at zero shift; feathering the letter out still left its static boundary dominant

**Fix:** measure camera motion as the median phase-correlation shift of textured tiles that do not touch the (dilated) identity mask, with each tile's mean removed (brightness flicker no longer reads as motion: 0.28 -> 0.21 %W leak)

**Check that now catches it:** blender-seedance-cinematic-pipeline/tests/test_pipeline.py test_different_camera_fails (now measures 0.624 %W = 2/320 exactly) and test_flicker_fails

**Evidence:** 22 Nov 2026, hybrid pipeline skill build
