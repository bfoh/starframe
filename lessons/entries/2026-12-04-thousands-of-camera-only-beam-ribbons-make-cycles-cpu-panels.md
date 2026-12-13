---
title: Thousands of camera-only beam ribbons make Cycles CPU panels slow; draw them in 2D from depth
date: 2026-12-04
discipline: render
cause_status: suspected
production: micaf_ident01
---
**Symptom:** Direction E storyboard panels with 1,247-2,298 emissive transparent beam ribbons took up to 235 s each at 480x200 / 16 samples.

**Cause (suspected):** Overlapping transparent emissive ribbons force deep transparent bounces per camera ray (transparent bounces 256). The evidence is confounded: the 235 s run (E07) had 2,298 mirrors and ribbons; the 11 s run had 1,247 larger mirrors and no ribbons. Not yet a controlled test.

**Fix:** Render the beauty without beams plus a 16-bit planar depth PNG (compositor File Output, view transform Raw), write each beam's 3D segment to JSON, and splat perspective-correct, depth-occluded, width-classed Gaussian lines in numpy (sb_e_beams.py, ~3 s per panel).

**Check that now catches it:** Compare render seconds with and without the Beams object on the same panel (panels.json seconds).

**Evidence:** productions/micaf_ident01/storyboard/_test_e/run3.log vs run4.log
