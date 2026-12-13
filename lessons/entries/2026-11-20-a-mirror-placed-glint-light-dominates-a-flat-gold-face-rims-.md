---
title: A mirror-placed glint light dominates a flat gold face; rims light the backdrop
date: 2026-11-20
discipline: lighting-vfx
cause_status: verified
production: bench_homemade
---
**Symptom:** Title rig on the HOME MADE reel: LIGHT-HIGHLIGHTS 0.69 whatever the card (0.1-0.4) or ring (20-120 W); on the emblem, 60 W rims turned the black ground into a grey wall

**Cause (verified):** Sweep: glint 0 W -> highlights 0.0035, 2 W -> 0.277, 10 W -> 0.69 (the 0.22-rough lobe spreads the glint over the whole face). Rims behind the subject light the dark_studio backdrop (no light linking in 3.6)

**Fix:** HOME MADE benchmark look: title_light_rig ring 50, card 0.2, glint 2, pool 0, no rims: reel and emblem final frames pass every gold check; emblem clipped px at the turn 315 max (v2 2739)

**Check that now catches it:** light_qc --gold on the last frame; clipped pixel count on turn frames 1,30,66,87

**Evidence:** productions/bench_homemade/stages/motion/c4_looktest_rig_*, c2_looktest_rig_rim0
