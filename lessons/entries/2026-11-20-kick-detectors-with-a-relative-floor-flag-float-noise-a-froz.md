---
title: Kick detectors with a relative floor flag float noise; a frozen join frame escapes the gap-2 kick detector
date: 2026-11-20
discipline: qc
cause_status: verified
production: 
---
**Symptom:** CAM-ANG-KICK FAIL on closeup_reveal and a tracking camera whose view never rotates (max 0.0002 deg/s); naive back-to-back join (B's first frame repeats A's last) passed CAM-ACCEL-KICK

**Cause (verified):** motion.local_spikes floor = 8 % of the series max: on a ~0 series it flags arccos round-off. A frozen frame spreads acceleration over 4 frames (7.4, 9.3, 4.6, 5.7 m/s2) so no frame is 3x both neighbours 2 frames away

**Fix:** camera_qc: CAM-ANG-KICK ignored when peak view rotation < 0.05 deg/s (sub-pixel, noted in the report); new CAM-STEP-JUMP (per-frame move changes > 2x while moving) catches frozen/duplicated frames and teleports

**Check that now catches it:** test_camera_qc_additions.py: fixed-direction truck passes, pan-rate step still fails CAM-ANG-KICK, repeated frame and teleport fail CAM-STEP-JUMP; no existing demo/production track changed result

**Evidence:** cinematography suite dry run 20 Nov 2026
