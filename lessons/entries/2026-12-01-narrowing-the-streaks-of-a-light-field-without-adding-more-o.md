---
title: Narrowing the streaks of a light field without adding more of them empties the field
date: 2026-12-01
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF blocking v04: capping bar width at 0.02 m (v03 0.045) so the bars read as streaks, not boards, dropped the field's mean lit share f148-158 from 0.554 to 0.455 (lower by 0.08-0.13 in every frame f146-162)

**Cause (verified):** Coverage scales with count x mean width (log-mean width 0.016 -> 0.009 m); the count stayed at 420

**Fix:** Scale the count with the width: 600 bars of the narrower width restored 0.558 with the dim-grey share unchanged (0.028)

**Check that now catches it:** PLAN-SPECTRUM-COVER on the first and second v04 full renders (stages/blocking/v04/_first_full/qc and qc)

**Evidence:** productions/micaf_ident01/stages/blocking/v04/BLOCKING_V04_REPORT.md section 1
