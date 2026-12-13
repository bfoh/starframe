---
title: Fading a glossy floor by Base Color and Specular leaves its grazing reflection; hiding it then pops
date: 2026-12-04
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF Direction C blocking v01 pass 1 (4 Dec 2026): the floor was faded out over f202-240 by scaling its Principled Base Color and Specular to 0, then hidden at f240. The floor's reflection of the glowing mark stayed strong to the end (mean luma 43.9 at f238, 36.7 at f239) and vanished in one frame (17.4 at f240): a visible pop, flagged by review_pack's motion graph as a cut.

**Cause (verified):** With Specular at 0 the Principled BSDF (Blender 3.6) still reflects at grazing angles, which is how a low camera sees a floor. Verified: the same frames re-rendered with the floor faded through a Mix Shader to a black Emission (Fac = 1 - fade) go 19.6 / 17.9 / 17.4 luma at f238-240, no step.

**Fix:** Fade a surface out by mixing its shader to black emission (or a holdout), keyed on the mix factor; never by Specular / Base Color alone. Hide the object only after the mix has reached black.

**Check that now catches it:** Plot mean luma per frame (review_pack motion.png) across any fade-to-hide: no single-frame step; a detected 'cut' where none was planned is the symptom.

**Evidence:** productions/micaf_ident01/scripts/blocking_c.py (ground mix in key_all); stages/blocking/C_v01/pass1_f183-260 vs frames/
