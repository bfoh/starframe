---
title: Rays from the lock-up camera still slide while the camera is settling
date: 2026-11-20
discipline: animation
cause_status: verified
production: bench_homemade
---
**Symptom:** c1 v4 (approach along each letter's ray): a critic saw every letter slide 15-30 px down-left in parallel, 'a diagonal slide-in from the upper right that crosses the emblem's reel'

**Cause (verified):** Measured on the track: from the lock-up camera each letter sat on its seat's ray (offset 0.005 W), but from the render camera at the arrival frames (0.78 m right, 0.33 m up while settling) every HOME MADE letter sat 0.045-0.054 W up-right of its seat; PRODUCTIONS, later, 0.007-0.021

**Fix:** bake_plan(cam_locs=...): for approach 'ray' the depth runs along the ray from the render camera at EACH frame through the seat. New letter_qc LA-SLIDE (warn, render camera, <= 0.02 W): v3 0.207, v4 0.054, v5 build 0.007

**Check that now catches it:** blender_test_benchmark_rigs 'moving camera: every letter stays on the CURRENT camera's ray'; letter_qc LA-SLIDE

**Evidence:** productions/bench_homemade/stages/motion/c1_letter_arrival_v4/review/CRITIC_A.md
