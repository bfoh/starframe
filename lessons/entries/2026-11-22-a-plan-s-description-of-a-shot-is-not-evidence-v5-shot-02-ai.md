---
title: A plan's description of a shot is not evidence: v5 Shot 02 aimed at the nearest stem and became one slab
date: 2026-11-22
discipline: camera
cause_status: verified
production: tipsy_proof02
---
**Symptom:** PLAN.md said Shot 02 showed P, I and T stems as receding planes; the zero-context critic and the blind viewer both saw one light plane filling the frame at local f43-55 (global 186-198), the Director's own failure case ('drifting beside one featureless slab').

**Cause (verified):** While the camera tracked left 6.8 m in front of the fronts, the heading turned right (-50 to -41 deg) so the centre ray swept across the P stem front (centre-ray hit x -0.48 to -0.66 H); a 20 m stem 10 m away fills the frame vertically and ~40 % horizontally. MEASURED: largest featureless region 0.62-0.75 of the frame (flat_region.py, 960x540 clay).

**Fix:** Path v6c: Shot 02 held ~0.45 H from the fronts with the heading kept along the row (-51 to -44 deg) so the stems stay foreshortened and the T-I opening is ahead; lit stills show 3-4 stems with lit side walls and the T arm instead of a dark front slab.

**Check that now catches it:** Before any 7 s render, check every shot's success condition on blocking frames with a number (scripts/flat_region.py on clay at fixed settings) and with lit stills; compute the centre-ray hit point on the fronts per frame from the plan.

**Evidence:** productions/tipsy_proof02/review/critics/v5_clay_specialist_critic.md; stages/v5/qc/flat_region_clay.json; stages/path_v6/v5_vs_v6_shot02.png; stages/path_v6c/v5_vs_v6c_lit_shot02.png
