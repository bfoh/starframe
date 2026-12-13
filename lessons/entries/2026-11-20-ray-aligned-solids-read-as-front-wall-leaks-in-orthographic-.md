---
title: Ray-aligned solids read as front-wall leaks in orthographic views
date: 2026-11-20
discipline: qc
cause_status: verified
production: bench_homemade
---
**Symptom:** VIEW-FRONT-WALLS 0.059 on the HOME MADE emblem although the lock-up silhouette passed (IoU 0.991)

**Cause (verified):** ray_align scales each back by k = (d + depth)/d about the lens (0.7-1.06 % here) so the walls vanish in the perspective lock-up camera; an orthographic camera sees the flared back. A/B on the same builder: 0.053 ray-aligned, 0 true geometry

**Fix:** Inspect a true (un-aligned) rebuild of the same parts; record the flare as ray_align_flare.json

**Check that now catches it:** view_qc on true-geometry views of c2 v2: FRONT-WALLS 0, REAR-MIRROR 0.993

**Evidence:** scratchpad A/B views 20 Nov 2026; productions/bench_homemade/stages/motion/c2_emblem_reveal_v2
