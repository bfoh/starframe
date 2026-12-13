---
title: A destination many metres down a dolly grows only at speed/distance: it is a speck for most of the move
date: 2026-12-04
discipline: camera
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF B v02: the far M at the tunnel's end was 2.9-3.5 % of the width over f80-124 in both renders (render 1 grew 2.9 -> 3.3 % over f92-124); render 2's critic: no visible target for ~2.5 s.

**Cause (verified):** Its screen size grows at v/D. The landing ends at the lock-up camera 13 m away at 135 mm, so in the tunnel D is 25-17 m and v/D is only 0.08-0.16/s. A zoom from 0.4 s after the crossing (render 2) helped only after f124, because a zoom at rest at its start barely moves for the first second.

**Fix:** Decide the target's minimum on-screen size for each beat first, then derive the distances (tunnel length, landing distance, when the zoom starts) from it; do not let the lock-up camera distance set the tunnel's scale.

**Check that now catches it:** From the camera log, the target's width fraction per frame over the beat where it should read: >= the chosen minimum (e.g. 6 %) from the first frame of that beat.

**Evidence:** productions/micaf_ident01/stages/blocking/B_v02/blocking_log.json and render1/blocking_log.json (land_mark_frac_of_width)
