---
title: Pixel pan estimators report kicks and stalls that are not in the camera: check the plan before acting
date: 2026-11-22
discipline: qc
cause_status: verified
production: tipsy_proof03
---
**Symptom:** Proof 03 critics read VID-PAN-KICK/SPEED curves as a head kick, gear change, stall and stutter in A, B and C.

**Cause (verified):** The global pan estimate drops when one uniform surface fills the frame and cancels when near and far layers move in opposite directions (parallax); the camera plans were smooth (e.g. C 11.9-12.1 deg/s, 1.45-1.52 H/s where a kick was reported).

**Fix:** Before changing a path, compare every flagged frame range with camera_plan speed and rotation and camera_qc kicks; treat pixel pan curves as content-dependent.

**Check that now catches it:** Plan speed/rotation tables in review/critics/*4_critic.md verification sections.

**Evidence:** productions/tipsy_proof03/review/critics/
