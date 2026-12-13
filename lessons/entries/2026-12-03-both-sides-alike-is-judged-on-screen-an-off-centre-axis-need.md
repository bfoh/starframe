---
title: 'Both sides alike' is judged on screen: an off-centre axis needs each side timed to its own reach
date: 2026-12-03
discipline: direction
cause_status: verified
production: micaf_ident01
---
**Symptom:** v10 render 2: both critics saw the gather empty the upper left first while the lower right persisted, though the strands went out by index symmetrically (farthest lit 147/148 px at f182)

**Cause (verified):** The gold strand sits off-centre: the frame reaches 199 px on its left and 165 px on its right, so equal distances empty 26 % of the left side but 10 % of the right

**Fix:** Scale the gather's index per side by its reach (COMB_GATHER_SIDE 1.0 / 0.83): each side's farthest lit strand as a share of its reach 0.74/0.71, 0.53/0.52, 0.32/0.33 (f182-186, p8)

**Check that now catches it:** Measure each side's farthest lit px as a share of the frame's reach on that side, per frame

**Evidence:** productions/micaf_ident01/stages/blocking/v10/diag/p8 vs render2/frames

**Refinement (v11, 3 Dec 2026): by reach far out, by count near the axis.** With the side shares alone, v11 render 1
kept exactly one strand more on the left than on the right over f230-237 (11/9 ... 2/1; MEASURED,
`productions/micaf_ident01/stages/blocking/v11/diag/check_critics2.txt`), and a critic read the left's strands as
lingering. Next to the axis the strands are the same distance apart on both sides, so the eye compares them by count.
Render 2 blends the side share to 1 as G falls from 8 to 4 (`COMB_GATHER_EVEN_BAND`; G x share stays monotone, so no
side holds): 5/5 at f234 ... 1/1 at f238, and PLAN-GATHER-ORDER still passes (0.89 strand).
