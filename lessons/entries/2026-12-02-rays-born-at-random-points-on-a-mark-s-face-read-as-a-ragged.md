---
title: Rays born at random points on a mark's face read as a ragged brush over the mark; start each where its ray leaves the outline
date: 2026-12-02
discipline: direction
cause_status: verified
production: micaf_ident01
---
**Symptom:** v08's burst: strands covered 49 % of the M's face by f127 and a ray was lit for only 15-75 % of its way to the frame edge (PLAN-BURST-OVERFACE 0.49, PLAN-BURST-CONT 0.36); colours mixed because each took the face colour at its random root.

**Cause (verified):** Roots drawn at random over the face, a reach of 0.55-0.6 (tips at 2.2x the root's distance from the vanishing point), and colour from the root's x.

**Fix:** Per strand, k = root distance / outline distance along the ray from the vanishing point; show View Z from face_z*k outward (lines parallel to the camera's travel keep that point on the outline every frame); colour by the ray's angle; birth by angle from the first strand.

**Check that now catches it:** Proof b1 (only these changes): OVERFACE 0.49 -> 0.017, CONT 0.36 -> 1.0; b2 with the gold strand also from the outline: OVERFACE 0.0.

**Evidence:** productions/micaf_ident01/stages/blocking/v09/V09_DESIGN.md
