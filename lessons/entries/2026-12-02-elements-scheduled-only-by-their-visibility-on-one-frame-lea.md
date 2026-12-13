---
title: Elements scheduled only by their visibility on one frame leave the rest at the default time
date: 2026-12-02
discipline: animation
cause_status: verified
production: micaf_ident01
---
**Symptom:** v07: the strand wall lost 38 % of its light in one frame at f186.

**Cause (verified):** Only the wall strands on screen at f196 were given out frames; the others still lit during the push (74 of 118) kept the default, the gather's first frame. VERIFIED by v08 proof g1: scheduling every strand lit at the push's start (on_c) removed the f186 drop (-9 %).

**Fix:** Schedule every element that is visible at ANY frame of the event, not one reference frame; log how many fall back to the default.

**Check that now catches it:** Count elements that keep the default (blocking_log gather_t1 length vs the lit set); PLAN-GATHER-SPREAD.

**Evidence:** productions/micaf_ident01/stages/blocking/v08/V08_DESIGN.md (V29 a)
