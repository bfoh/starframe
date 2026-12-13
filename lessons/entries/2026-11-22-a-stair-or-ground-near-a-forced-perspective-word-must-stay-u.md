---
title: A stair or ground near a forced-perspective word must stay under the sight plane at its FRONT edge
date: 2026-11-22
discipline: identity
cause_status: verified
production: tipsy_proof04
---
**Symptom:** Hero silhouette fell from IoU 0.997 to 0.9877, boundary p95 2.0 px (FAIL): every letter foot trimmed ~1.8 px at 960x540

**Cause (verified):** The ascent stair's top step was level with the sight plane PI at its back edge (plaza edge), so its front edge stood 0.0789 x tread (0.29 m) above PI and, seen from the hero centre, rose above the word's baseline

**Fix:** Set the last step's top to PI at its FRONT edge minus a small sink (chamber.py: z_top = zpi(ye - t) - sink); generally, any surface in front of the letters must stay under the plane through the hero centre and the baseline

**Check that now catches it:** silhouette_p03 on the hero ID render: IoU 0.9961, boundary p95 0 px after the fix

**Evidence:** Proof 04 W3/W4, 22 Nov 2026
