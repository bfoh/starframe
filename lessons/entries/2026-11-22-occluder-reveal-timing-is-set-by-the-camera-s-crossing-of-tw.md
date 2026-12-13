---
title: Occluder reveal timing is set by the camera's crossing of two lines through the occluding edge
date: 2026-11-22
discipline: camera
cause_status: verified
production: tipsy_proof04
---
**Symptom:** Reveal intervals came out at 0.21 s and 0.25 s (too fast) although key velocities looked slow

**Cause (verified):** The word is fully hidden while the camera is above the line through the lip with slope tan(word top) and fully visible below the line with slope tan(baseline); the interval is the time to cross that band. Gaussian path smoothing also carries the fast approach speed into the key, so key 'vel' values understate the real speed there

**Fix:** Place explicit keys inside the band (here s 4.4 m behind C / 2.5 m below, then 1.5 m / 1.0 m) so the camera crosses it at about 9 m/s; check the measured word-visibility 10->90 % interval, not the key velocities

**Check that now catches it:** conv_metrics --id: occluder_clearing_frames_0.1_to_0.9 = 8 (0.33 s, A2) and 12 (0.50 s, A3); REVEAL_GEOMETRY.png

**Evidence:** Proof 04 A2/A3, 22 Nov 2026
