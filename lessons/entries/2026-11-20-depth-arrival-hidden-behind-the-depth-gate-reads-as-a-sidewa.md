---
title: Depth arrival hidden behind the depth gate reads as a sideways type-on, and QC passed it
date: 2026-11-20
discipline: animation
cause_status: verified
production: bench_homemade
---
**Symptom:** Letter benchmark c1 v2 passed letter_qc 12/12, but a zero-context critic reported 'the letters never visibly arrive in depth ... a sideways type-on rather than an approach from darkness'

**Cause (verified):** Measured from the track: letters reached 50 % transmittance at 29 % of their travel time with only 6.6-8.4 cm of 60 cm depth left, so they grew just 4-6 % while visible. At 85 mm the camera is ~5.7 m away, so even the full 0.6 H depth is only ~10 % growth. LA-SCREEN-TRAVEL counted travel the viewer could not see

**Fix:** letter_qc: LA-VISIBLE-GROWTH (growth while visible >= 0.15, practice value) and visible-only screen travel; v2 now FAILS (0.023). Demo v3: depth 3.0 H / 2.4 H, gate near face 1.5 H behind the plane -> worst visible growth 0.214

**Check that now catches it:** test_benchmark_qc.test_depth_hidden_behind_gate_fails_visible_growth; letter_qc on c1 v2 FAIL, v3 build PASS

**Evidence:** productions/bench_homemade/stages/motion/c1_letter_arrival_v2/review/CRITIC_A.md
