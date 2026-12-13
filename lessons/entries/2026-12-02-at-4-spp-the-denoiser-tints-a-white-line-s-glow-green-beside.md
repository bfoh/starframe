---
title: At 4 spp the denoiser tints a white line's glow green beside dark glossy surfaces
date: 2026-12-02
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF v05 and v06 f344-347: the glow around the closing white hairline read green-cyan (glow px RGB 31,39,28; 921 px with G > R+5), though the line is warm white #FFF4E2 and the glare is neutral. Both critics saw it in two versions.

**Cause (verified):** OpenImageDenoise (RGB + albedo + normal) at the blocking stage's 4 samples, next to pieces with a black base colour and specular 0.35. Reproduced and removed on v06's scene: denoiser off -> glow (33,29,22) and 0 green px; pieces' specular 0 with the denoiser on -> 11 green px; glare muted -> 31 glow px instead of 1193 (the glare only spreads the denoised colour).

**Fix:** Turn the dark pieces' specular to 0 once they have wiped out (v07 PIECE_SPEC_OFF f340); keep the denoiser, which is part of the stage preset. Re-measure at look-dev with more samples.

**Check that now catches it:** PLAN-EXIT-HUE: median G - R of the glow px (luma 20-100) around the exit hairline <= 2 (v06 +7).

**Evidence:** productions/micaf_ident01/stages/blocking/v07/diag/tint_test/RESULT.md
