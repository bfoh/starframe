---
title: A shape that widens while its line is still drawing in grows a second prong: order the two moves
date: 2026-12-03
discipline: animation
cause_status: verified
production: micaf_ident01
---
**Symptom:** v12 render 2, first try: the keystone widened over f278-290 while the gold strand was still drawing in (f275-285); at f280-282 the widening shape showed beside the still-long line as two prongs (diag/r2a_join_fork.png).

**Cause (verified):** The widening shape is anchored on the keystone's own axis and length, while the drawing-in line still runs past it; overlapping the two eases shows both outlines at once. VERIFIED: with the draw-in f275-283 and the widening f280-293 (most of the widening after the draw-in) the fork is gone (diag/r2b_join) and the strand adds 0 px outside the keystone from f284 (check_strand_outside_r2.txt).

**Fix:** Run the line's draw-in to (nearly) its end before the shape's width takes most of its growth; overlap only the soft tails of the two minimum-jerk curves.

**Check that now catches it:** Render the join frames alone; subtract a render without the line (SF_PLAN_SET LAST_STRAND false) and count lit px the line adds outside the shape grown by 2 px; must be 0 once the widening is visible.

**Evidence:** productions/micaf_ident01/stages/blocking/v12 (render 2, 3 Dec 2026)
