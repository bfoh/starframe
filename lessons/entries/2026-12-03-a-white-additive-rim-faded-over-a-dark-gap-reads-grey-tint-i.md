---
title: A white additive rim faded over a dark gap reads grey: tint it to the surface's colour before it fades
date: 2026-12-03
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** v10 render 1, f111-113: the cut's white rims, fading out over the M's narrowing face, read as grey bars (up to 378 near-neutral px, sat < 0.25, luma 40-200, in the M's region)

**Cause (verified):** The rims are white emission over transparency. At half strength white over black is mid-grey, and the face under them was already opening into strands, so nothing coloured sat behind them

**Fix:** Mix the rim's emission from white to the brand ramp of world x (RIM_TINT_A, f106-110) before RIM_A fades it (f108-114); f104-106 unchanged

**Check that now catches it:** Count near-neutral px (sat < 0.25, luma 40-200) in the mark's region on every frame of a light hand-off; a coloured mark should give 0

**Evidence:** productions/micaf_ident01/stages/blocking/v10/diag/p7 vs render1/frames (0 grey px f108-116 vs 63-378)
