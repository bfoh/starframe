---
title: Full-resolution gate could be bypassed after set_stage
date: 2026-11-20
discipline: render
cause_status: verified
production: 
---
**Symptom:** Raising resolution or percentage after bl.set_stage would have rendered 1920x1080 without approval

**Cause (verified):** The check ran only when the stage preset was applied

**Fix:** bl.guard_resolution() checks the effective size immediately before every render; project hook asks before Blender -a/-f renders

**Check that now catches it:** blender_test_render_gates (11 expectations)

**Evidence:** 20 Nov 2026
