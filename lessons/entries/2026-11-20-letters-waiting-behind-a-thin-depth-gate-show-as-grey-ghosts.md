---
title: Letters waiting behind a thin depth gate show as grey ghosts
date: 2026-11-20
discipline: animation
cause_status: verified
production: bench_homemade
---
**Symptom:** Letter benchmark v1: unarrived letters visible as grey shapes from frame 1 (strip review)

**Cause (verified):** Gate density 3.0 per metre with letters waiting 0.35-0.6 H behind the plane leaves 16-39 % transmittance

**Fix:** Solve gate density so every letter waits at <= 2 % (density = ln(50)/min distance); new LA-PREROLL check

**Check that now catches it:** letter_qc LA-PREROLL: v1 track 1.0 FAIL, v2 0.02 PASS; v2 strip shows no ghosts

**Evidence:** productions/bench_homemade/stages/motion/c1_letter_arrival_v1 vs _v2 review strips
