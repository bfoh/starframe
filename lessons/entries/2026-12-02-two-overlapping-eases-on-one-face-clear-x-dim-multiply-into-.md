---
title: Two overlapping eases on one face (clear x dim) multiply into a fade far shorter than either
date: 2026-12-02
discipline: animation
cause_status: verified
production: micaf_ident01
---
**Symptom:** v09 render 3: both zero-context critics said the M's faces dissolved in about 6 frames, not the intent's half a second; the faces were keyed to clear over f131-143 (12 f) and dim over f135-144 (9 f).

**Cause (verified):** The visible level is the product of the two eases; both fall fastest in their middles, which coincide, so the product went 88 -> 4 luma over f135-141 (95 % -> 5 % in about 5 frames). Measured on a faces-only proof with every strand dark (diag/faces_only).

**Fix:** Key ONE visible level (1 - smoothstep over the wanted span) and drive a single control from it (here opacity only, the level held), then check the span on a faces-only proof.

**Check that now catches it:** diag/face_region.py median luma on a faces-only proof: count the frames from 95 % to 5 % (render 3: ~5; render 4 proof h2_faces: 12, f131-143).

**Evidence:** productions/micaf_ident01/stages/blocking/v09/V09_DESIGN.md
