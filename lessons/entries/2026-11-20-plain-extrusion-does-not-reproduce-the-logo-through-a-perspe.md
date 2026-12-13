---
title: Plain extrusion does not reproduce the logo through a perspective lock-up
date: 2026-11-20
discipline: identity
cause_status: verified
production: 
---
**Symptom:** Final-frame silhouette IoU 0.967 (300 mm) down to 0.866 (50 mm); side walls visible

**Cause (verified):** Back faces of a straight extrusion project outside the front outline in perspective

**Fix:** ray_align(): scale back-face vertices onto the lock-up camera's view rays; re-run whenever the lens changes

**Check that now catches it:** SIL-IOU >= 0.98 at the lock-up lens (silhouette_compare.py); blender_test_lockup_geometry

**Evidence:** run_logo_pipeline lens sweep, 20 Nov 2026: 85 mm aligned 0.9924; other lenses fail
