---
title: A face faded by emission alone stays opaque and hides what is behind it until it disappears
date: 2026-12-01
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF v06 proofs 2-3: mean luma rose +11.7 in one frame at f144-146 while the faces faded and the strands behind the mark's plane were meant to show through gradually.

**Cause (verified):** Lowering an emission shader to 0 leaves a black but opaque surface; the lines behind it stayed hidden through the fade and appeared together when the face was removed. Seen directly at f144 (faces dim, nothing behind them visible).

**Fix:** Mix the face's shader with a Transparent BSDF and key the mix so the face clears a few frames ahead of its emission fade (FACE_CLEAR_A f137-146 against the fade f141-146): proof 4 +9.8, proof 5 +7.2 (rule <= 8).

**Check that now catches it:** Render every frame of the fade and check the largest one-frame mean-luma step (PLAN-ENTRY-STEP) and that the background is visible through the face mid-fade.

**Evidence:** productions/micaf_ident01/stages/blocking/v06/V06_DESIGN.md, _proof2.._proof5
