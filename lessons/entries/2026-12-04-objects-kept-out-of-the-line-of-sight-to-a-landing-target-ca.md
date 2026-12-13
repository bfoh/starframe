---
title: Objects kept out of the line of sight to a landing target cannot carry the speed into the landing: near the end the clear corridor is the frame
date: 2026-12-04
discipline: direction
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF B v03: panes were extended past the tunnel's end towards the landing so something would keep passing the camera while it decelerates. Raising the tail from 5 to 29 panes moved the last pane in frame only from f188 to f191; the M then grows alone on black for 2 s (f192-240).

**Cause (verified):** No pane may enter the corridor from the camera to the far M's outline, so the target stays readable. Near the landing that corridor (the target's box scaled toward the camera) is about 0.76 of the M's box at 0.5 m before the end, which already contains the whole frame footprint at that range; panes outside it leave the frame about 0.7 m before they would pass the lens. Verified: two pane distributions (proof 1, render) ended within 3 frames of each other.

**Fix:** Hand the speed over with something allowed in the line of sight late (elements that pass over the target near the end and fade by distance), or end the passing elements earlier and keep the camera's deceleration shorter, or accept a target-only landing and judge it at normal speed.

**Check that now catches it:** Per frame, count passing elements in frame (projected rectangles) through the deceleration; compare the frame where the count reaches 0 with the camera's speed there.

**Evidence:** productions/micaf_ident01/stages/blocking/B_v03 (proof1/blocking_log.json vs blocking_log.json panes_in_frame; qc/v03_aims.json)
