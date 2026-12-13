---
title: Pixel cut and stall detectors misfire on clay reveals; check the camera plan before believing them
date: 2026-11-22
discipline: qc
cause_status: verified
production: tipsy_proof04
---
**Symptom:** video_motion flagged a 'cut' at the reveal frame and critics inferred a keyframed switch-on and a reversal of the climb

**Cause (verified):** The word and distant masses clear the lip in the same frame (large image change with a smooth camera); a forward move toward distant geometry while yawing makes a near-static image although the camera keeps 24-29 m/s

**Fix:** Before acting on a pixel 'cut', 'stall' or 'reversal', read per-frame steps, height and pitch from camera_plan.json; report the plan values next to the pixel flag

**Check that now catches it:** A2v2: camera steps 0.89->0.32 m/frame smooth over f262-280, height monotonic over f240-300 (claims refuted); A3v2: 24-29 m/s through the 'stall'

**Evidence:** Proof 04 v2 critics, 22 Nov 2026
