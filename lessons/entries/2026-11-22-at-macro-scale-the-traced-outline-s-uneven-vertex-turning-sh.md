---
title: At macro scale the traced outline's uneven vertex turning shows as wobble in gold bevel reflections
date: 2026-11-22
discipline: identity
cause_status: suspected
production: tipsy_hybrid01
---
**Symptom:** Hero A (S spine at about 6 m field width): the highlight band along the gold bevel bends back and forth, reading as hammered rather than machined.

**Cause (suspected):** The C2 S outline has 532 vertices at 0.20 m spacing with uneven turn per vertex (median 2.2, p95 8.6, max 17.7 degrees); smoothed normals interpolate those steps into visible ripples in a mirror-like reflection (MEASURED outline statistics; link to the ripple INFERRED).

**Fix:** Not fixed: smoothing the traced geometry needs the Director's approval. Options: curvature-smoothed resampling validated by silhouette IoU at wordmark scale, rougher gold for macro shots, or a broader soft source in the reflection.

**Check that now catches it:** Turn-angle statistics of the outline; macro render before/after with the same light; silhouette_compare at the lock-up.

**Evidence:** productions/tipsy_hybrid01/hero/renders/A_v1
