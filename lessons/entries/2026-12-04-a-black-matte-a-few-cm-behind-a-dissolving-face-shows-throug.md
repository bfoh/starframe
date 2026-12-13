---
title: A black matte a few cm behind a dissolving face shows through its cut edges by parallax at close range
date: 2026-12-04
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF B v02 proof 1, f88-90: a dark brown band inside the M's cut edges as the face dissolved, 10-20 cm from the lens.

**Cause (verified):** The face was 6 cm deep and the matte (black, with an M-shaped hole) 7 cm behind its front face; from close range the eye sees past the face's edge onto the matte, and the half-transparent face mixes its colour with that black. Proof 3 with a 9 mm deep face and the matte 1.1 cm behind it showed a clean edge.

**Fix:** Keep a matte that frames a dissolving surface within ~1 cm of it (scale the copy's depth down); check the edge at the closest distance at which the face is still partly opaque.

**Check that now catches it:** Render the frames where alpha is 0.1-0.6 and the camera is nearest; the band just inside the edge must not be darker than the face on either side.

**Evidence:** productions/micaf_ident01/stages/blocking/B_v02/render1/proof_r1 (proof 1) vs render1/proof (proof 3)
