---
title: Rushing a small opaque plate through translucent sheets shows the black world between the last sheets
date: 2026-12-04
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** B v01 render 1: black slivers f151-154 as the camera rushed a 0.3 m window; video_motion VID-PAN-KICK at f153

**Cause (verified):** once the opaque plate hides everything behind it, only the few sheets between camera and plate cover the rest of the frame, and the black world shows in their gaps

**Fix:** a plate large enough (0.8 m) to cover the frame while 0.6 m of sheets are still in front: 0.0 % near-black pixels f149-158, VID-PAN-KICK empty

**Check that now catches it:** per-frame share of near-black pixels (max channel < 30) over the last 20 frames before the join

**Evidence:** productions/micaf_ident01/stages/blocking/B_v01/BLOCKING_B_V01_REPORT.md
