---
title: Edge-on, the emblem breaks into lit fragments: the roof and walls get no light, the geometry is whole
date: 2026-11-21
discipline: lighting-vfx
cause_status: verified
production: bench_homemade
---
**Symptom:** c2 v5 (2.75 s) and v6 (f61-83, about 0.85 s): critics saw 'a floating finial block and a thin bar in near-darkness' instead of a thick solid object at the moment the turn should prove its thickness

**Cause (verified):** Critic's test 1 on the saved v6 scene: render_mask silhouette at f62/72/82 is connected top to bottom (rows 71-158), but only 33-48 % of it is lit above 0.05 luma and 20-27 of 88 rows have no lit pixel. The rig lights faces and bevels for the lock-up; the turn light is a horizon band seen only by glossy rays; nothing reaches the roof's top and end faces side-on

**Fix:** Not fixed yet. v6 shortened the edge-on pass (61 -> 18 frames within 20 deg). Candidates: a soft top light or side card that the walls see edge-on, ramped out before the lock-up; check with lit-share of the silhouette per frame

**Check that now catches it:** lit share of the render_mask silhouette per frame through the turn (critic test 1)

**Evidence:** productions/bench_homemade/stages/motion/c2_emblem_reveal_v6/review/CRITIC_A.md
