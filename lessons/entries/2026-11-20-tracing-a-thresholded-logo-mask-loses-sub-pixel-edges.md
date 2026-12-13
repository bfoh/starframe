---
title: Tracing a thresholded logo mask loses sub-pixel edges
date: 2026-11-20
discipline: identity
cause_status: verified
production: 
---
**Symptom:** Trace round trip IoU 0.972-0.982, below 0.99; thin strokes eroded

**Cause (verified):** Contours traced on a binarised mask quantise every edge to whole pixels

**Fix:** Trace the coverage field at 0.5 (alpha, or luma normalised between Otsu class means); rasterise the check in edge coordinates with 4x supersampling

**Check that now catches it:** TRACE-IOU >= 0.99, TRACE-BOUNDARY-P95-PX <= 1.0 (logo_reconstruct.py)

**Evidence:** STARFRAME test logo, 20 Nov 2026: 0.9905 after the fix
