---
title: Generated float image went black after a colour-space change, so the vignette dimmed the whole frame
date: 2026-11-20
discipline: lighting-vfx
cause_status: verified
production: 
---
**Symptom:** title_comp vignette darkened the frame centre as much as the corners (centre 0.600 vs 0.706 with amount 0.4); film grain std 0.002 instead of ~0.03; a 4-demo render batch had to be stopped and re-run

**Cause (verified):** Blender 3.6.23: setting image.colorspace_settings.name on a GENERATED image after image.pixels.foreach_set regenerates it (all zeros); image.pack() on a generated image does nothing unless file_format is set. The mask image was 0 everywhere, so MixRGB multiply applied (1 - amount) uniformly.

**Fix:** title_comp._float_image: write pixels last, never touch colorspace (float buffers are Linear by default), set file_format OPEN_EXR, then pack().

**Check that now catches it:** tests/blender_test_looks.py: 'vignette: centre unchanged', 'vignette: corners darker', 'grain: visible', 'grain: reproducible' (compositor-only recomposite of a flat EXR)

**Evidence:** probe_pack.py / probe_pack2.py in the session scratchpad, 20 Nov 2026; blender_test_looks.py first run
