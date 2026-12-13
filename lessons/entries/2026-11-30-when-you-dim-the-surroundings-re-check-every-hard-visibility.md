---
title: When you dim the surroundings, re-check every hard visibility switch
date: 2026-11-30
discipline: lighting-vfx
cause_status: suspected
production: micaf_ident01
---
**Symptom:** MICAF blocking v02: at the entry into the cut, the frame loses its light in one frame (mean luma 56.5 -> 30.5 at f139->140; v01 only -5.1). Both zero-context critics named it the most important problem.

**Cause (suspected):** v01 hard-hid the cut cards from f140 (CUT_HIDDEN_A) against near-clip glare. While the faces were bright that cost 5 code values. v02 dimmed the faces to 0.3, so the cards became most of the light, and the same hide became the biggest light drop in the film. Not yet reproduced by a test render.

**Fix:** Replace hard hide_render switches on light-carrying objects with fades, or drop them once the reason has gone (the cards are additive now). Re-check old switches whenever the level around them changes.

**Check that now catches it:** Mean-luma step at every frame where an object's visibility changes; flag any step > 8 code values (proposed limit).

**Evidence:** productions/micaf_ident01/stages/blocking/v02/BLOCKING_V02_REPORT.md section 5 row 1
