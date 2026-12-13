---
title: Warm-white letters rendered greige: albedo 0.80 + key 2.0 gives L* 65 vs the logo's 98
date: 2026-11-21
discipline: lighting-vfx
cause_status: suspected
production: tipsy_pilot001
---
**Symptom:** Critics: letters read putty/greige; measured T face L* 65.0, dE2000 22.7 vs logo fill

**Cause (suspected; the symptom is measured, the cause has not been reproduced):** diffuse albedo 0.80 under a 2.0 sun at 50 deg elevation on vertical faces (cosine falloff), viewed through Filmic Medium High Contrast (bl.py default on 3.6). Test: re-render f311 with albedo 0.9 / key 3.0 and measure.

**Fix:** Target a measured face L* (85-92) at look-dev: raise albedo/key, measure the face with the ID mask

**Check that now catches it:** qc_brand_followups.json: T front median Lab vs logo fill

**Evidence:** productions/tipsy_pilot001/stages/motion/v8_lit_960/qc_brand_followups.json
