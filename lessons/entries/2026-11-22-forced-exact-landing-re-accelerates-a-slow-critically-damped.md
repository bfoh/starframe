---
title: Forced exact landing re-accelerates a slow critically damped arrival
date: 2026-11-22
discipline: camera
cause_status: verified
production: WB_01_academy
---
**Symptom:** MC-B v1: camera_qc CAM-ANG-KICK at frame 186 of 192; camera speed rose 0.033 -> 0.076 m/s over frames 184-187 just before landing.

**Cause (verified):** starframe.easing.spring_follow(exact_end_frames=8) fades the remaining residual (0.2 % of the move, omega 2.2) into the last 8 frames with a min-jerk blend; when the residual is larger than the natural decay over those frames, the camera speeds up again before stopping. Reproduced from the baked track (frames 184-187).

**Fix:** For zeta = 1 arrivals: spring_follow(..., exact_end_frames=0) and divide the series by its last value (no overshoot is possible for a critically damped follower of a monotone guide, so the scaled curve only decelerates and lands exactly). academy_mc.py arrival_profile() v2.

**Check that now catches it:** camera_qc --ease-ends: CAM-ANG-KICK / CAM-ACCEL-KICK empty; speed series monotone after its peak.

**Evidence:** KNOWLEDGE_BASE/MASTER_IDENT_REFERENCES/WB_01_warner_bros_studio_logo/6_original_demonstrations/MC_B_monumental_camera/qc/track_camera_qc.md (v1); scripts/academy_mc.py arrival_profile
