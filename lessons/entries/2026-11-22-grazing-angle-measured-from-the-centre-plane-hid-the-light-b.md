---
title: Grazing angle measured from the centre plane hid the light behind a proud rim
date: 2026-11-22
discipline: lighting-vfx
cause_status: verified
production: WB_01_academy
---
**Symptom:** MC-A probe: the first 1-2 s rendered black although the strip light was 'grazing at -3 deg' and then '+1.5 deg'.

**Cause (verified):** The angle was measured about a vertical axis through the object's centre plane (y = 0), but the rim stands 1.2 m proud of it; rays from the strip reached the terraces only through the medallion body. Verified by geometry and by the re-render after moving the pivot to the rim's front plane (glints from frame 1).

**Fix:** Pivot grazing lights on the object's FRONTMOST plane; then low angles light the far risers one by one (outside-in reveal, MEASURED lit-radius p10 3.16 m -> 0.76 m over frames 1-60).

**Check that now catches it:** Probe frames 1, 12, 24 at EEVEE 480x270 before a full proof; mc_measure.py --mc A lit share > 0 at frame 1.

**Evidence:** KNOWLEDGE_BASE/MASTER_IDENT_REFERENCES/WB_01_warner_bros_studio_logo/6_original_demonstrations/scripts/academy_mc.py build_A gfn()
