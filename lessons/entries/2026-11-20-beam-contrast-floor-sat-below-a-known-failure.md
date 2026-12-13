---
title: Beam contrast floor sat below a known failure
date: 2026-11-20
discipline: lighting-vfx
cause_status: verified
production: 
---
**Symptom:** BEAM-CONTRAST floor 0.06 passed beams weaker than STARBOY's 0.07 pulse that critics called not followable

**Cause (verified):** Threshold chosen without the known failure value

**Fix:** Floor raised to 0.10; demo beam density 0.09 -> 0.16 measured 0.1092

**Check that now catches it:** BEAM-CONTRAST >= 0.10 (light_qc.py)

**Evidence:** STARBOY audit; demo_projector_beam, 20 Nov 2026
