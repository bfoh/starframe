---
title: A camera turning fast across large uniform surfaces reads as a stall
date: 2026-11-22
discipline: camera
cause_status: suspected
production: tipsy_proof02
---
**Symptom:** Both v6c critics saw a near-hold at global ~213-230 (local 70-84) and then 'a stop followed by a surge', although the plan turns the view at 18-19 deg/s there.

**Cause (suspected):** Suspected: the frame is filled by large smooth stems and the arm underside while translation is slow (0.37-0.40 H/s), so the turn produces little image change (0.007-0.014 per frame in clay) and the pan estimator reads ~0.

**Fix:** Not fixed. Keep textured or edge-rich forms in frame during fast turns, or move translation into that window.

**Check that now catches it:** Per-frame image change (and pan estimate) over the window vs the plan's angular speed; a turn above ~10 deg/s with change below ~0.02 flags a hidden move.

**Evidence:** productions/tipsy_proof02/review/DIRECTOR_REVIEW_PROOF02.md section 5 item 7
