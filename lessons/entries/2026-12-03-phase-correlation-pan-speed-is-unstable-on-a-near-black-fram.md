---
title: Phase-correlation pan speed is unstable on a near-black frame with one bright line: identical pictures gave 118.6 and 291.8 %W/s
date: 2026-12-03
discipline: qc
cause_status: verified
production: micaf_ident01
---
**Symptom:** v11 VID-PAN-SPEED peaked at 183.9 %W/s (render 5: 97.0) at g248, shot B's second frame, though g247-252 match render 5's f199-204 within 1 code value

**Cause (verified):** With almost no texture, the phase-correlation peak is decided by a few pixels; 1-code-value differences moved it (raw g248 291.8 vs f200 118.6; g250 10.1 vs f202 48.1). The event is the strand widening into the keystone (D-17), not a pan

**Fix:** Do not read VID-PAN-SPEED/KICK on near-black, low-texture frames as camera motion; check the camera track or camera_qc for the same frames before acting

**Check that now catches it:** Compare raw pan_pctw_s on frames that are identical within 1 code value across versions

**Evidence:** productions/micaf_ident01/stages/blocking/v11/qc/video_motion_raw.json, ../v10/qc/video_motion_raw.json
