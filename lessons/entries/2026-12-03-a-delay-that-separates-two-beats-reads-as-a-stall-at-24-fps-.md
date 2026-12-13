---
title: A delay that separates two beats reads as a stall at 24 fps: overlap the next beat's start with the end of the last
date: 2026-12-03
discipline: animation
cause_status: verified
production: micaf_ident01
---
**Symptom:** v10 render 2: f116-118 the striped M held still (mark-box change 5.0, 4.5) before the unfold surged (to 14.2 a frame by f133); both critics read a stop-start rhythm

**Cause (verified):** COMB_OUT0 = 0.58 m of the clock made every strand wait until the last band had narrowed (p1's fix for solid corners left while lines ran out), which left 3 frames in which nothing grew

**Fix:** COMB_OUT0 0.40: the unfold starts as the last bands narrow; f117-118 change 8.8 / 7.1 (p8)

**Check that now catches it:** Per-frame change inside the subject's box over the whole act; any run of 2+ frames below half its neighbours' level is a stall

**Evidence:** productions/micaf_ident01/stages/blocking/v10/diag/p8 vs render2/frames
