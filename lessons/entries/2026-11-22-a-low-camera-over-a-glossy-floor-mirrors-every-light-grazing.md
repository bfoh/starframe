---
title: A low camera over a glossy floor mirrors every light: grazing Fresnel ignores Specular, and rim strips behind the word wash the floor
date: 2026-11-22
discipline: lighting-vfx
cause_status: verified
production: tipsy_hybrid01
---
**Symptom:** Hero C probes p3-p8: the floor in front of TIPSY glowed white, pink and gold and was the brightest area, even with Specular 0.08-0.2 and a near-black base colour.

**Cause (verified):** From 1.5-3 m against 20 m letters the floor is seen at grazing incidence, where Principled reflectance tends to 1 whatever Specular is; the red/gold rim strips (behind and above the word, 180-degree spread) were what it mirrored. VERIFIED: switching the rims off removed the wash (probe t_norim).

**Fix:** Floor = diffuse + capped Glossy layer (Mix factor = refl, about 0.08); rims as vertical strips level with the letters, just behind the front plane, spread 40 degrees, so only the 45-degree bevels see them.

**Check that now catches it:** Render with rims off/on; light_qc on the letters; check the floor is not brighter than the fronts.

**Evidence:** productions/tipsy_hybrid01/hero/scripts/hero_scene.py (cove_material, comp_C)
