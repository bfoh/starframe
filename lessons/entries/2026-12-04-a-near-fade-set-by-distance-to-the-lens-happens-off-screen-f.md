---
title: A near fade set by distance to the lens happens off screen for anything off the axis: it leaves by the frame edge first
date: 2026-12-04
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF B v04 render 2: the brief asked for blades 'fading before they reach the lens'. The zero-context critic saw the nearest blades leave the frame edges large and undimmed (f127-168), the dive reading as 'a pulsing sweep of slabs heavy at the edges'. The doorway's 2.5 cm outline band did the same at the crossing (16-22 % of the frame height at f120-121).

**Cause (verified):** VERIFIED by the scene's geometry (qc/checks/blade_exit_depth.py), matching the frames: with a 30 mm lens a blade 0.3-0.5 m off the axis leaves the 2.40:1 frame at a view depth of 0.3-1.27 m (median 0.71 m). The fade ran from 0.6 m to 0.12 m view depth, so 60 % of the 72 blades left the frame before it began and the median blade left at full opacity. The window band had no near fade at all.

**Fix:** Not built yet (proposed as render 3): fade each blade over the last part of its own path to the frame edge, from a per-blade frame-exit depth stored as a face attribute; give the window band a near fade too.

**Check that now catches it:** Before rendering, compute for each object that should fade the depth at which it leaves the frame (corners against the lens's half-angles) and the fade factor it has there; any object leaving at more than about 0.3 fails.

**Evidence:** productions/micaf_ident01/stages/blocking/B_v04/qc/checks/blade_exit_depth.json; review/critic_1.md (issues 2, 3)
