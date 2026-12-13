---
title: At 4 spp the denoiser overshoots thin emissive lines past their colour: measure clipping with the denoiser off first
date: 2026-12-03
discipline: render
cause_status: verified
production: micaf_ident01
---
**Symptom:** v10 proof: 1.5-px red strands at emission 1.0 (brand R 230) read R 255 in 13-31 % of the lit px (f150, f180); G stayed at the brand's 34, so it was not a brighter emission

**Cause (verified):** OpenImageDenoise at 4 samples sharpens thin bright lines on black and overshoots their peak. Rendered at 64 samples without the denoiser, the same strands read 0 % at R 255, peaks R 212-214

**Fix:** Render thin-line acts at 64 samples without the denoiser (micaf_plan.COMB_CLEAN, a per-frame frame_change_pre handler); never lower an emission to hide the overshoot

**Check that now catches it:** Render the frame twice (preset vs SF_RENDER_SET samples 64, denoise false) and compare the share of R >= 254 with G < 100

**Evidence:** productions/micaf_ident01/stages/blocking/v10/diag/nodenoise vs diag/p5
