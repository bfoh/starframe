---
title: A glossy floor without Fresnel at roughness 0.35 smears the big lights across the floor
date: 2026-11-22
discipline: lighting-vfx
cause_status: verified
production: tipsy_hybrid01
---
**Symptom:** H03 probe w5: near-black floor base rendered mid-grey (mean 0.34)

**Cause (verified):** the Glossy layer (Mix 0.05-0.1, roughness 0.35) reflected the very large, very bright area lights; refl 0 gave 0.009, top+fill off gave 0.074

**Fix:** cap the gloss mix at 0.025 and roughness 0.22 (world_v3 stone_floor), and hide the Glow sources from glossy rays (glow_glossy=0)

**Check that now catches it:** probe w6 series: floor luma with refl 0 / lights off isolates the gloss term

**Evidence:** productions/tipsy_hybrid01/hero/probes/w5_*, w6_*
