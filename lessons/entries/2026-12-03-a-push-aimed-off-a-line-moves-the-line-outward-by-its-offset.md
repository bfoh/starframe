---
title: A push aimed off a line moves the line outward by its offset times the scale change
date: 2026-12-03
discipline: camera
cause_status: verified
production: micaf_ident01
---
**Symptom:** v10 render 4: two critics saw the gold strand slide 11-19 px right over f110-198 with no change of slant, and read it as a sideways slide; the pan estimator read 0

**Cause (verified):** Camera A keeps its aim point on one pixel and pushes in; the strand lay 19.1 px (perpendicular) from that pixel at f110 and the picture grew x1.591 by f198, so the strand moved outward 11.3 px; along-strand motion is invisible on parallel lines, so the push reads as a slide

**Fix:** Aim the push on the line that must stay put (pivot on the focal feature), or accept the drift and say so; if the line's end is fixed by the next shot, the move has to happen somewhere before the cut

**Check that now catches it:** Fit the aim pixel from two frames (offset grows with the planned spacing); predict the line at three other frames: v10 predicted -9.2/-12.6/-15.2 px at f130/150/170, measured -9.3/-12.7/-15.2 (stages/blocking/v10/diag/check_c3.py)

**Evidence:** productions/micaf_ident01/stages/blocking/v10/render4/review/critic_checks.md
