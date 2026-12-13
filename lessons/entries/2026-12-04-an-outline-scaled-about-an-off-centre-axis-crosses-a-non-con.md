---
title: An outline scaled about an off-centre axis crosses a non-convex mark: logo-shaped gates on the camera's path cover the target behind them
date: 2026-12-04
discipline: direction
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF B v04: M-shaped gates (the window frame's 2.5 cm band, every 1.3 m behind the doorway) were planned so the camera would dive through one after another toward the far M. The geometric check covered 10-20 % of the lit far M for every gate (f93-125) before anything was rendered.

**Cause (verified):** The camera's axis runs through P on the M's Bridge, a band about 0.2 m wide, while the M is 0.91 m wide and has two notches, so it is not star-shaped about P. In perspective each gate is the M scaled about P by s = d_far / (d_far - d_gate); for any s up to about 6 the scaled outline's band, about 0.1 s m from P across the Bridge, lands on the far M's pillars. Verified by sampling the far M's area against every gate's band, frame by frame (gate_cover in blocking_b4.py).

**Fix:** Do not repeat a non-convex mark's outline along a camera axis that is off its centre while the same mark is the target. Frame the target with elements placed outside the corridor to it at their own depth (v04: rings of 45 deg blades on an ellipse round the corridor), or move the axis to the mark's centre if the design allows.

**Check that now catches it:** Before building any frame or gate on the path: for every frame from when the target is lit until the camera passes the gate, the share of the target's area behind the gate's band (sample points q, covered if q/s is inside the band); keep only gates at 0.

**Evidence:** productions/micaf_ident01/scripts/blocking_b4.py --profile (SF_GATE with GATES_Y = (1.3, 2.6, 3.9, 5.2, 6.5))
