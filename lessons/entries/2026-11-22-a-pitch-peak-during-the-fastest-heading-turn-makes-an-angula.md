---
title: A pitch peak during the fastest heading turn makes an angular-acceleration kick
date: 2026-11-22
discipline: camera
cause_status: verified
production: tipsy_proof02
---
**Symptom:** camera_qc CAM-ANG-KICK FAIL at f214 on path v5 draft; the view turn rate dipped 16.84 -> 16.53 deg/s then rose to 21.4.

**Cause (verified):** Pitch keys peaked at f216 (22.5 deg) while the heading turned at 18 deg/s; the pitch rate reversed +4 -> -12 deg/s, so the combined angular speed dipped and recovered. plan_ang_check.py reproduced the spike at f214 from the plan alone.

**Fix:** Put the pitch maximum where the heading rate is low (f196) and descend monotonically; peak view rotation fell to 19.95 deg/s with no spike.

**Check that now catches it:** python3 productions/tipsy_proof02/scripts/plan_ang_check.py camera_plan.json before every render (same local_spikes as camera_qc).

**Evidence:** productions/tipsy_proof02/camera/path_v5.json
