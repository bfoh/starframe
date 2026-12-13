---
title: A big reflection card meant for the letters' sidewalls also mirrors in the floor; a grazing floor boost overshoots the horizon
date: 2026-11-22
discipline: lighting-vfx
cause_status: verified
production: tipsy_hybrid01
---
**Symptom:** H04 L2 at 1280x720: frame C's floor bottom-right corner lifted 0.044 -> 0.196 (warm grey wash) by a 200 m card placed for frame B's sidewalls. Earlier, a grazing-angle floor reflectivity boost meant to soften B's dark horizon line made a bright band instead (probe peaks 0.377 and 0.519 under a 0.16-0.19 sky; step 0.041-0.056).

**Cause (verified):** Verified: (1) the card's mirror image in the floor (z -> -z) lies about 16 deg inside C's frame edge; narrowing it to 120 m and moving it right took the corner to 0.074 at probe size with 94 % of B's sidewall gain kept. (2) The boost raises reflectivity exactly where the floor meets the bright haze, so it brightens instead of hiding the edge (measured p1/p2 profiles). The cause of the dark line itself (floor extending past the haze) is only suspected: floor_size 1700 went with the step falling, but was not tested alone.

**Fix:** Place reflection cards with a reflection-direction pass for the letters AND check their floor mirror image in every camera that sees the floor; never fix a horizon by boosting grazing reflectivity.

**Check that now catches it:** lightstudy_h04.py on every camera (floor corner luma, horizon step); compare with the reference at the same resolution and samples (probes bias clipping and gold saturation).

**Evidence:** productions/tipsy_hybrid01/hero/review/H04_LIGHTING_REPORT.md; qc/H04_light_final.json, qc/H04_light_p4.json, qc/H04_light_p2.json
