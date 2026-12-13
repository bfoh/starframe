---
title: Black-and-white masks were read as all subject
date: 2026-11-20
discipline: qc
cause_status: verified
production: 
---
**Symptom:** light_qc separation and beam checks silently missing for masks without alpha

**Cause (verified):** The loader used only the alpha channel, which is 1 everywhere in an opaque PNG

**Fix:** Use alpha when it varies, else luminance

**Check that now catches it:** test_light_qc (synthetic masks)

**Evidence:** 20 Nov 2026
