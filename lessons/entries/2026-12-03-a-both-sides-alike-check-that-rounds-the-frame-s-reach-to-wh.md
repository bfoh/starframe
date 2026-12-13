---
title: A both-sides-alike check that rounds the frame's reach to whole strands can fail a gather that is in step
date: 2026-12-03
discipline: qc
cause_status: verified
production: micaf_ident01
---
**Symptom:** v11 PLAN-GATHER-ORDER failed (1.16 strands > 1 at f228) although the side shares (1.0 / 0.83) matched the frame's real reach ratio (0.82)

**Cause (verified):** The check divided each side's outermost lit strand by the frame's reach rounded to a whole strand; v11's reach 18.59 -> 19 (left) and 15.31 -> 15 (right) rounded in opposite directions and alone produced the difference (0.65 with the reach unrounded)

**Fix:** Measure the frame's reach continuously (the plane coordinate at the frame's edge / spacing), not as the largest whole strand index in the frame

**Check that now catches it:** plan_qc.py PLAN-GATHER-ORDER now prints both: unrounded (the check) and rounded (as before)

**Evidence:** productions/micaf_ident01/stages/blocking/v11/diag/check_cover_gather.py
