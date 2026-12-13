---
title: A keyed hide_render cannot be overridden by setting it in a diagnostic script
date: 2026-12-02
discipline: process
cause_status: verified
production: micaf_ident01
---
**Symptom:** v07 tint test part 1: the 'hair hidden' and 'pieces hidden' variants rendered exactly like the full scene, so two variants were invalid and nearly misread as evidence.

**Cause (verified):** hide_render is animated (keyframed) on those objects; at render time the F-curve re-evaluates and undoes the value the script set. Part 2 removed the hide_render F-curves first and the hidden objects then disappeared.

**Fix:** In any diagnostic that hides or changes a property, remove that property's F-curve first (obj.animation_data.action.fcurves.remove) or keyframe the override; then check the variant actually differs from the base render before reading it.

**Check that now catches it:** A diagnostic variant whose frame is identical to the base render (mean |d| = 0) is reported as invalid, not as a result.

**Evidence:** productions/micaf_ident01/stages/blocking/v07/diag/tint_test2.py; productions/micaf_ident01/stages/blocking/v07/diag/tint_test/RESULT.md
