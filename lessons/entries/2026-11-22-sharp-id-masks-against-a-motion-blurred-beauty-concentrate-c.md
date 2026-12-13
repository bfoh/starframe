---
title: Sharp ID masks against a motion-blurred beauty concentrate composite edge error in fast moves
date: 2026-11-22
discipline: qc
cause_status: suspected
production: tipsy_hybrid01
---
**Symptom:** Every composite version had its worst outline drift in f25-84 (the fast move): v2 1.86 px there against 0.13 px in the hold.

**Cause (suspected):** The masks are rendered sharp while the beauty carries motion blur, so blur trails fall outside the mask and the plate shows through (pattern MEASURED, cause INFERRED). A 32-spp undenoised soft alpha (v4) traded this for speckle (2.47 px).

**Fix:** Render a denoised motion-blur alpha at the beauty's sample count, keep letter-edge speed low in hybrid shots, or use a letter-free plate.

**Check that now catches it:** hybrid_qc segments f1-24 / f25-84 / f85-100 / f101-120 for composites v2 and v4.

**Evidence:** productions/tipsy_hybrid01/review/SIM_COMPOSITE_VALIDATION.md
