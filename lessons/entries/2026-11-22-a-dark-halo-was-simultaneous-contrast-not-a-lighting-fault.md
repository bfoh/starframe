---
title: A 'dark halo' was simultaneous contrast, not a lighting fault
date: 2026-11-22
discipline: qc
cause_status: verified
production: WB_01_academy
---
**Symptom:** MC-C: the wall inside the white ring looked darker than the wall outside, in EEVEE and in Cycles; GTAO radius was reduced in vain.

**Cause (verified):** Pixel values: inside 109-110/255, outside 99-106/255; a render with the fragments invisible to camera showed the wall evenly lit. The eye darkens a mid-grey enclosed by white.

**Fix:** Measure pixel values (and render a diagnostic with the occluders hidden from camera) before changing light or render settings.

**Check that now catches it:** Row profile through the subject in the full and diagnostic renders; wall values equal within noise.

**Evidence:** KNOWLEDGE_BASE/MASTER_IDENT_REFERENCES/WB_01_warner_bros_studio_logo/6_original_demonstrations/MC_C_recognition_moment (diagnostic 22 Nov 2026)
