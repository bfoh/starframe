---
title: ffmpeg filter graph with split into freezeframes deadlocked
date: 2026-11-20
discipline: qc
cause_status: suspected
production: 
---
**Symptom:** QC self-test hung 12-38 min, ffmpeg at 0 % CPU; it had passed in the foreground earlier

**Cause (suspected):** split fed both inputs of freezeframes; under heavy load every ffmpeg thread parked on a condition variable (macOS sample, 20 Nov). Adding -nostdin did not help, so stdin was not the cause

**Fix:** Compose test frames in numpy and let ffmpeg only encode; never feed one split into two inputs of the same filter

**Check that now catches it:** demo_qc_catches_defects.py completes (9/9) under load: 2.5 min on 20 Nov

**Evidence:** 20 Nov 2026 render_demos / run_tests runs
