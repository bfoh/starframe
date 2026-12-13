---
title: A volumetric depth gate crossed at peak speed pops letters on; dark letters need a black ground
date: 2026-11-20
discipline: animation
cause_status: verified
production: bench_homemade
---
**Symptom:** c1 v3/v4: letters went from absent to full white in 1-2 frames (critic: 'pop on rather than emerging from darkness')

**Cause (verified):** Measured: 10 % -> 90 % transmittance in 0-1 frames: the exponential gate's soft zone (0.34 m) was crossed at the move's peak speed. A Python sweep showed no gate position/depth/lead that gave >= 6 frames of emergence AND >= 0.15 visible growth AND a finished depth before the landing: one curve drove both

**Fix:** LA.light_up: per-letter mix with black (Attribute OBJECT 'sf_vis') over 12 frames from f0, plus a dense 'curtain' gate BEHIND every start for a black ground (without it the ground was (9,9,13) and the unlit letters showed as a black wordmark from frame 1, look test). New LA-EMERGE (>= 6 frames, practice): v3/v4 0, v5 build 7. PRODUCTIONS travel 24 -> 28 frames to keep visible growth >= 0.15

**Check that now catches it:** test_benchmark_qc test_offset_start_slides_and_gate_pops; blender_test_benchmark_rigs light_up checks; stills f1-22 at 3x gain

**Evidence:** productions/bench_homemade/stages/motion/c1_letter_arrival_v4/review/CRITIC_A.md
