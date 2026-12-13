---
title: Arc-length timing ignores the frame numbers on path keys
date: 2026-11-21
discipline: camera
cause_status: verified
production: tipsy_pilot001
---
**Symptom:** Moving a key's frame number did not change when the camera reached it

**Cause (verified):** path_samples(timing='arc') distributes samples by the speed profile (PATH_SPEED) along arc length; key frames only define shape

**Fix:** Edit the speed lambda (glide, r0, r1, peak, e0) or use timing='keys'

**Check that now catches it:** camera log position at the key frame before/after the edit

**Evidence:** productions/tipsy_pilot001/scripts/proof01_scene.py PATH_SPEED
