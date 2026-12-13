---
title: A move that must start from a readable still pose needs a minimum-jerk start, not keys interpolated from a zero key
date: 2026-12-03
discipline: animation
cause_status: verified
production: micaf_ident01
---
**Symptom:** v12 proof p1: the tunnel was keyed with PCHIP from (f186, 0) to (f212, 1); by f188 the wall's edge strands already leaned about 3 deg, and v12 f188 differed from v11 f188 in 27,491 px (largest 236), so the upright wall the Director asked to keep barely read

**Cause (verified):** PCHIP sets a zero slope at an interior zero key but its cubic still rises at once; at 1/L the first two frames put the vanishing point about 3,000 px away, enough to tilt strands 170 px from the axis by 3 deg over the frame's height

**Fix:** Open with a minimum-jerk curve from the frame the still pose should end (f190): edge lean 0.1 deg at f191, 0.73 at f192 (computed)

**Check that now catches it:** Compute the edge strands' lean per frame from the plan before rendering, and compare the first frames of the move with the previous version pixel by pixel (diag/check_identity.py)

**Evidence:** productions/micaf_ident01/stages/blocking/v12/diag/p1_pchip_stopped, check_identity.py
