---
title: Catmull-Rom between two equal rotation keys still moves: hold a locked orientation explicitly
date: 2026-12-01
discipline: camera
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF v06: the strand rig's vanishing point, meant to stay on the cut's centroid until f146, dipped 1.7 px at f120, which slid the strands' roots across the mark's face.

**Cause (verified):** The rig's yaw/pitch were interpolated with Catmull-Rom through keys at f100 and f146 with equal values; the next key's different value bends the segment between the equal keys (overshoot), so the orientation was not constant.

**Fix:** Return the held orientation exactly (yaw0, pitch at AIM) for every frame up to the end of the hold, and start the spline only after it.

**Check that now catches it:** Project the planned vanishing point for every frame of the hold and require a drift under 0.1 px (blocking_log vp_px).

**Evidence:** productions/micaf_ident01/scripts/blocking_a.py strand_emanate rot(f); stages/blocking/v06/V06_DESIGN.md
