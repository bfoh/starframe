---
title: A wall of thin lines rolling in its plane strobes backwards above about half a spacing per frame at the frame's corners
date: 2026-12-03
discipline: animation
cause_status: verified
production: micaf_ident01
---
**Symptom:** v11 proof q1: the comb wall rolled 35 deg in 24 frames (minimum jerk) about the gold strand; at its peak (f174-176) the corners' strands moved 0.69 of their spacing per frame and read as turning the other way at 24 fps without motion blur

**Cause (verified):** Wagon-wheel aliasing: once a line moves more than half its spacing in one frame, the nearest line in the next frame lies behind it, so the eye pairs the wrong lines. A roll moves the corners fastest (radius x turn rate), so the corners alias first

**Fix:** Compute the per-frame shift across the lines at the frame's corners (radius x d-angle / spacing) from the camera track before rendering; keep it <= 0.4. For v11: 38-frame legs at an even rate with 30 % minimum-jerk ramps, pivot at the point of the gold strand nearest the frame centre (0.367), instead of 24/12/24 minimum jerk (0.69)

**Check that now catches it:** PLAN-ROLL-STROBE (plan_qc.py): largest corner shift per frame in spacings over the roll, <= 0.4

**Evidence:** productions/micaf_ident01/stages/blocking/v11/diag/q1, V11_DESIGN.md
