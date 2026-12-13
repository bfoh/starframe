---
title: Opacity = level^2.2 does not give the wanted display fade on a face whose colour sits near clipping; calibrate from a proof
date: 2026-12-02
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** v09 proof h1: faces keyed to opacity = visible^2.2 over f129-145 (planned 95 % -> 5 % over f131-143) faded over 9 frames, f133-142; the first frames barely changed.

**Cause (verified):** The brand red's channel is near clipping, so removing the first 30 % of opacity cost only 4 % of the displayed luma (faces-only proof h1_faces: opacity 0.69 -> display 0.96, 0.43 -> 0.84, 0.22 -> 0.64).

**Fix:** Render a faces-only proof, tabulate display level against opacity, and invert the table for the wanted display curve (micaf_plan.FACE_ALPHA_OF_DISPLAY).

**Check that now catches it:** Faces-only proof h2_faces with the table: 95 % -> 5 % over f131-143 (12 f), at most 9 luma levels a frame.

**Evidence:** productions/micaf_ident01/stages/blocking/v09/V09_DESIGN.md
