---
title: Silhouette compare on an RGB render gives IoU 0.40: render the silhouette as RGBA
date: 2026-11-21
discipline: qc
cause_status: verified
production: tipsy_pilot001
---
**Symptom:** silhouette_compare reported IoU 0.40 for a correct front orthographic

**Cause (verified):** film_transparent without image_settings.color_mode='RGBA' saves RGB, so the alpha mask is empty/background

**Fix:** Set color_mode='RGBA' for silhouette renders (now 0.9895)

**Check that now catches it:** silhouette_compare SIL-IOU

**Evidence:** productions/tipsy_pilot001/scripts/geometry_inspection.py
