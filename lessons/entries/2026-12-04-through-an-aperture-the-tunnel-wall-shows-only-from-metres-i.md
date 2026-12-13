---
title: Through an aperture the tunnel wall shows only from metres in: darkening a tube's first metres leaves the open window lit
date: 2026-12-04
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF B v03 proofs 2 and 3: the tube wall was made dark at its entrance (light rising to full over 2.5 m, then over 4 m) so the open M would show a dark mouth, yet the open M still showed lit orange wall edge to edge.

**Cause (verified):** Geometry: a ray through an aperture edge at lateral offset r, seen from distance d, meets a wall of radius R only at depth d*(R/r - 1) behind the aperture. For the M at f86 (d = 1.97 m) that is 1.5 m behind the face at the top and bottom and 3.4 m at the sides, where a 4 m smoothstep is already at 94 %. Verified by proof 4: dark for 3 m and full by 5 m made the inside dark.

**Fix:** Compute the depth at which rays through the aperture meet the wall for the frames the window must read, and keep the wall dark beyond it (v03: dark 0-3 m, rising 3-5 m, MOUTH = (3.0, 5.0)).

**Check that now catches it:** For the window frames, list the wall depths hit by rays through the aperture's outline (d*(R/r - 1)) and the wall's light there; render the window frames and check the inside's mean value against the face's.

**Evidence:** productions/micaf_ident01/stages/blocking/B_v03/proof2, productions/micaf_ident01/stages/blocking/B_v03/proof3, productions/micaf_ident01/stages/blocking/B_v03/proof4 (scripts/blocking_b3.py MOUTH comment)
