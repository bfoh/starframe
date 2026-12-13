---
title: Zeroing pixels before a line or vanishing-point fit draws false edges along them; leave their gradients out instead
date: 2026-12-02
discipline: qc
cause_status: verified
production: micaf_ident01
---
**Symptom:** v08 design: the strands' least-squares meeting point (plan_qc._tensor, near-white px set to 0 first) rose 7.0 px at f143->144 on crossing variant B and 9.0 px on v07, and the v07 report called the critics' 'rise' PARTLY CONFIRMED on that value.

**Cause (verified):** Setting the white rims' pixels to 0 inside lit strands leaves two strong straight edges along each rim, and the fit follows them. VERIFIED: the same scenes re-rendered with only the rims dark (RIM_A 0) measured 1.3 px (B) and 2.9 px (v07, gradual over f137-143); widening the zeroed band by 1 px made B worse (7.0 -> 11.1 px).

**Fix:** Keep the image as it is and drop the gradient samples within 3 px of the pixels to ignore (_tensor(Y, exclude=mask)); it agrees with the rims-dark renders within 1.0 px. Corrected the v07 report with an erratum.

**Check that now catches it:** When a measure masks part of the picture, re-render one case with that part really absent and compare; stages/blocking/v08/diag/vp_mono_amend.md.

**Evidence:** productions/micaf_ident01/stages/blocking/v08/V08_DESIGN.md (V28 b); diag/xBr, diag/x07r
