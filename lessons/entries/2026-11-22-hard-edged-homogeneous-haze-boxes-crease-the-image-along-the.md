---
title: Hard-edged homogeneous haze boxes crease the image along their edges
date: 2026-11-22
discipline: lighting-vfx
cause_status: verified
production: tipsy_hybrid01
---
**Symptom:** H03 C v2: two faint diagonal lines converging to the vanishing point in each upper corner (local gradient up to 0.031 vs 0.004 elsewhere), invisible at a glance, obvious contrast-stretched and certain to crawl in motion

**Cause (verified):** the haze ring was homogeneous boxes; the chord through a box grows linearly from 0 at an edge, so the scattered light has a slope discontinuity along every box edge seen from outside (the ring's top inner edge at x=-95 m, z=60 m). Probe w25: same camera/world, hard boxes show the lines, one smooth-density field does not

**Fix:** world_v3.py --opt haze_soft=1: one Haze_outer box with density = haze_back * max(smoothstep behind / sides / front) * top fade (heterogeneous, step rate 0.05 ~ 6 m); cost x2.8 at probe size

**Check that now catches it:** contrast-stretch the sky/background band of every frame (1-99 percentile) and look for straight lines; measure local gradient p99/max in the corners

**Evidence:** productions/tipsy_hybrid01/hero/probes/w25_base vs w25_soft
