---
title: Cross-fading two camera legs that meet at a join swerves and reverses the pan
date: 2026-11-20
discipline: camera
cause_status: verified
production: 
---
**Symptom:** handoff truck->orbit: CAM-JERK-KICK at f61 and f85 (join f73 +-12 frames); view rate 1.7 -> 0.3 -> 10.6 deg/s, i.e. the pan first ran the wrong way; lateral accel 0.32 -> 0.13 -> 1.19 m/s2

**Cause (verified):** (1-h)A + h B of two curves that cross at the join with different slopes has slope (1-h)A'+hB'+h'(B-A); B-A changes sign at the join, so h'(B-A) pushes the wrong way first (-16 % for min-jerk h). A linear radius ramp on the orbit leg also tilted its end tangent 13 deg (a corner).

**Fix:** shot_rigs._rate_blend: f=(1-h)fA+h fB-I(s)+I_tot h with I=int h'(fB-fA): slope turns monotonically, C2 at window edges; leg_orbit eases radius/height with a min-jerk shape so its ends are tangent to the circle

**Check that now catches it:** blender_test_shot_rigs.py handoff: no kicks, speed 2nd difference <= 0.5 % at the join, cut_qc CUT-CAM-VEL 0.0018 / CUT-CAM-ROT 0.009 deg/s

**Evidence:** cinematography suite dry run 20 Nov 2026 (demo_camera_suite.py rig=handoff)
