---
title: Near lights scatter in a haze volume and veil the whole frame
date: 2026-11-22
discipline: lighting-vfx
cause_status: verified
production: tipsy_hybrid01
---
**Symptom:** H03 probe w2: a grey veil over the frame with the far Glow at 0; the letters lost contrast

**Cause (verified):** every light scatters in a homogeneous haze box by default; the key, fill and top lights close to the camera lit the air between camera and letters

**Fix:** ob.visible_volume_scatter = False on every light except the far Glow sources (world_v3.py main); the haze is lit only by the sky and the Glow

**Check that now catches it:** probe w3 vs w2: same scene, the veil is gone, background still lit by the Glow

**Evidence:** productions/tipsy_hybrid01/hero/probes/w2_*, w3_*
