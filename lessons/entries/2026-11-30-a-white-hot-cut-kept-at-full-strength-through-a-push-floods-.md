---
title: A white-hot cut kept at full strength through a push floods the frame white
date: 2026-11-30
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF blocking pre-v01: 62 % of pixels above luma 240 at f139-141 (studio rule <= 60 %)

**Cause (verified):** the cut light (emission 6-14) and the blades leaving it grew with the push until glare and the blades covered most of the frame

**Fix:** dim the cut and turn it warm before the camera reaches it (CUT_U 7 -> 0.6, CUT_WARM from f122), so the blades carry the brightness; re-measure the white share on every frame

**Check that now catches it:** PLAN-WHITE-SHARE <= 0.60 on every frame (v01: 0.567 at f141)

**Evidence:** productions/micaf_ident01 blocking v01, 30 Nov 2026
