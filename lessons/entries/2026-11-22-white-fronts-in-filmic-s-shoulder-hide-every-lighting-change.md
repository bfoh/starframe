---
title: White fronts in Filmic's shoulder hide every lighting change
date: 2026-11-22
discipline: lighting-vfx
cause_status: verified
production: tipsy_hybrid01
---
**Symptom:** H03 probe w7: key x2.25 moved the front faces only 0.87 -> 0.89; the fronts stayed flat whatever the light

**Cause (verified):** at exposure 0 the white fronts sit in the Filmic shoulder, so gradients and falloff are compressed to nothing

**Fix:** lower the exposure (about -0.8 to -1.3 EV) and shape the fronts with a wide high key bar (falloff top to bottom), then measure top vs bottom per glyph

**Check that now catches it:** w8: ex -1.2 gave I stem 0.80/0.78/0.72 top/mid/bottom; H03 C v1 top 0.84 bottom 0.71 (H02 0.89/0.87)

**Evidence:** productions/tipsy_hybrid01/hero/probes/w7_*, w8_*
