---
title: Inspection camera ignored its rotation: every geometry view rendered empty
date: 2026-11-20
discipline: qc
cause_status: verified
production: bench_homemade
---
**Symptom:** Emblem benchmark c2 v1: all five orthographic inspection views were black; view_qc still PASSED VIEW-SIDE-PROFILE (1.778) on an empty frame

**Cause (verified):** bl.add_camera aims with a quaternion (rotation_mode QUATERNION); setting rotation_euler afterwards has no effect, so the camera kept a 5.7 deg tilt and the emblem sat 2 m out of the ortho frame. view_qc read an RGB file without alpha as 100 % subject

**Fix:** emblem_reveal.inspection sets rotation_mode XYZ before rotation_euler, keeps the shot camera, writes RGBA; view_qc subject = opaque AND lit, new VIEW-COVERAGE check (0.5-95 % of frame) fails an empty view

**Check that now catches it:** view_qc on the v1 empty views: VIEW-COVERAGE FAIL {0,35,90,180: 0.0}; re-inspection of the same scene: coverage PASS

**Evidence:** productions/bench_homemade/stages/motion/c2_emblem_reveal_v1/views_v1_empty_camera_bug
