---
title: Flat polished gold facing the lens mirrors all or nothing
date: 2026-11-20
discipline: lighting-vfx
cause_status: verified
production: 
---
**Symptom:** HOME MADE reel final frame dull (LIGHT-HIGHLIGHTS 0.006, FORM-RANGE 0.25) under metal_studio; a front card at 60/150/500/1200 W gave highlights 0.63/0.94/0.995/0.998 and clip up to 70 %

**Cause (verified):** a flat face at the lock-up mirrors one direction (behind the camera): with roughness 0.22 it reflects either darkness or the whole card, so there is no usable middle setting

**Fix:** give the face something to break the mirror: a gradient source/environment, brushed anisotropy or directional bump (Skill 5 rigs); never solve it with energy

**Check that now catches it:** light_qc --gold on the final frame: LIGHT-HIGHLIGHTS in [0.03, 0.4] and GOLD-SAT >= 0.3

**Evidence:** productions/bench_homemade/stages/motion/c4_looktest_card*/qc_light_f188.md, 20 Nov 2026
