---
title: A push set as an exponential on the distance to a face brakes to a stop at the face
date: 2026-12-04
discipline: camera
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF B v01 f86-93: the push into the M's face ended in a flat field of colour; the picture changed under 1.1/255 per frame while the critic saw the dive stall.

**Cause (verified):** Distance to the face d(t) = d0*exp(-k t) gives a camera speed k*d that falls with d: it peaked at 2.6 s and was ~0 at the face, so everything behind the face barely moved. Read in v01's code and log; v02 render 1 with a speed profile (min-jerk ramp, then held speed through the face at 1.99 m/s) measured >= 3.0/255 per frame over f80-96.

**Fix:** Drive a push-through by the camera's own speed (ramp up, hold or rise through the surface), not by an exponential on the distance to it; take the image-scale feel from the speed, and derive positions by integrating it.

**Check that now catches it:** Per-frame mean |f - (f-1)| over the crossing must stay above ~1.5/255 while the camera moves; the camera log's speed at the crossing must be > 0.

**Evidence:** productions/micaf_ident01/stages/blocking/B_v02/render1/qc/frame_change.json; scripts/blocking_b.py vs scripts/blocking_b2.py
