---
title: A mitred inset of a logo outline with sharp cut tips throws the tip vertex across the shape
date: 2026-12-04
discipline: modeling
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF B v03: a rim made by insetting the M's outline 14 px with mitred corners put the inner vertex of the upper cut's tip at z = -0.177 m, below the M's bottom edge (-0.13); it would have drawn a spike across the mark.

**Cause (verified):** At a reflex corner of opening angle a, a miter reaches w / sin(a/2) from the corner. The M's two cuts end in tips of about 10 and 14 deg, so the miter is about 11 w (0.29 m for w = 2.5 cm). An inward offset (erosion) rounds reflex corners with an arc of radius w; only convex corners are mitred. Verified: with arcs the inset is a simple 23-point polygon inside the M's box.

**Fix:** Inset by erosion: miter convex corners, arc reflex corners (scripts/blocking_b3.py inset_poly), or use a geometry library's buffer(-w).

**Check that now catches it:** After any inset: the polygon is simple (no crossing edges) and every point lies inside the original; render it once over the original.

**Evidence:** productions/micaf_ident01/scripts/blocking_b3.py (inset_poly, poly_simple; SF_RIM in --profile); productions/micaf_ident01/stages/blocking/B_v03/proof5_bad
