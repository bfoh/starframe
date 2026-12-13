---
title: Frame-wide flash check misses a flash on a small subject
date: 2026-11-20
discipline: qc
cause_status: verified
production: bench_homemade
---
**Symptom:** Light-to-object flash control: TX-FLASH 0.026 PASS although the object turns to metal inside a 2-frame flash

**Cause (verified):** The reel fills 4.5 % of the frame; the frame mean barely moves. In the subject region the jump is 0.203 (good render 0.034)

**Fix:** transform_qc --mask adds TX-FLASH-SUBJECT (<= 0.08, practice value calibrated on this one pair)

**Check that now catches it:** transform_qc on good v1 PASS 0.034, flash control FAIL 0.203

**Evidence:** productions/bench_homemade/stages/blocking/c4_light_to_object_flash/qc_transform.md
