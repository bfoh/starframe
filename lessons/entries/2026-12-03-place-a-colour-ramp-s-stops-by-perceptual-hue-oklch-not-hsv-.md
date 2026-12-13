---
title: Place a colour ramp's stops by perceptual hue (OKLCH), not HSV: an HSV-even red-to-orange ramp leaves the left third one red
date: 2026-12-03
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** v11 render 1: the wall's hue was even in HSV (0.26-0.35 deg rms off a straight line across the frame), yet both critics read the left ~40 % as one flat red with the change to orange near the centre

**Cause (verified):** HSV hue is not perceptual between red and orange: in OKLCH the left third of the frame spanned 3.4 deg of hue, the middle 6.7 and the right 12.3 (f188), so the red end looked flat (verified: render 2, the same six stops placed by OKLCH hue, measures 7.4-7.9 deg per third, 0.15-0.17 deg rms off a line)

**Fix:** Place gradient stops by OKLCH hue (micaf_plan _hue_ok, COMB_WALL_SPACE 'oklch'); here #EE4A2D moved 0.42 -> 0.23 of the width, #F25F30 0.62 -> 0.42, #F77635 0.82 -> 0.69; the stop colours and end colours are unchanged

**Check that now catches it:** diag/check_ramp.py: OKLCH hue of each strand along a row against x; report rms off a straight line and the span per third of the frame

**Evidence:** productions/micaf_ident01/stages/blocking/v11/diag/check_ramp_r2.txt, render1/review/critic_1.md, critic_2.md
