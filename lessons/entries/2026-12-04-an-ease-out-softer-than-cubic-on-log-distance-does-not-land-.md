---
title: An ease-out softer than cubic on log distance does not land a long pull-back
date: 2026-12-04
discipline: camera
cause_status: verified
production: micaf_ident01
---
**Symptom:** B v01 render 1: the pull-back to the lock-up stopped dead; camera_qc CAM-STEP-JUMP at f249, 0.077 m/frame one frame before the stop (26 % of peak speed)

**Cause (verified):** e = 1-(1-u)^1.6 on log distance: speed ~ dist * (1-u)^0.6, and dist is largest (13 m) at the end, so the speed only collapses in the last 2 frames

**Fix:** e = 1-(1-u)^3 (ease-out cubic): still leaves at once, speed falls smoothly (0.0254, 0.0065, 0.0011, 0.0003 m at f240/245/248/249)

**Check that now catches it:** camera_qc on the pull-back track: CAM-STEP-JUMP empty; print the last 10 per-frame steps

**Evidence:** productions/micaf_ident01/stages/blocking/B_v01/BLOCKING_B_V01_REPORT.md
