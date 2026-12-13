---
title: 2D beam lines that pass near the lens must be clipped to the frustum before sampling, or they print as dotted speckle
date: 2026-12-04
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** Direction E shot-3 panels (E07-E09): the 2D beam pass laid a blotchy, bokeh-like warm carpet over the field and the stele's lower face; fading the beams by fraction of length (fade_in 0.45) changed nothing (mean added light identical, E07 10.48, E08 23.05, E09 9.35 sRGB).

**Cause (verified):** Mirrors behind the camera send beams that pass ~20 m under the lens on their way to the M. Clipped only at the near plane, such a line projects to tens of thousands of pixels, mostly off-screen; samples were spread evenly along the whole projection and capped at 9,000, so the on-screen part got a sample every ~10 px and printed as dots. Verified: clipping each 3D segment to the four side planes (plus a blur margin) before sampling turned the dots into continuous streaks on the same data (E08 on-screen samples 105,209 -> 447,534; _test_e/contact7e.png vs contact7f.png).

**Fix:** Liang-Barsky clip of the camera-space segment against the near plane and the four frustum sides (margin 5 % W + 40 px) in sb_e_beams.py, then sample. For shots looking along the beams, draw only a window measured in metres before the target (tail_m) rather than a fraction of the beam.

**Check that now catches it:** Render the beam layer alone for a panel whose camera stands inside the field and look for dotted lines; on-screen sample spacing must be <= 0.5 px.

**Evidence:** productions/micaf_ident01/storyboard/scripts/sb_e_beams.py (frustum clip); _test_e/contact7d.png, contact7e.png, contact7f.png
