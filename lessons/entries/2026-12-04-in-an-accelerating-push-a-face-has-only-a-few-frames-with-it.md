---
title: In an accelerating push a face has only a few frames with its whole outline in frame: open a window there and it never reads
date: 2026-12-04
discipline: direction
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF B v02: the M was meant to turn into a window onto the tunnel during the push. Render 1 (dissolve 0.75 -> 0.12 m) and render 2 (2.0 -> 0.6 m): both zero-context critics saw no window, only texture and a hole appearing in the face.

**Cause (verified):** Render 1: the dissolve began after the M's edges had left the frame. Render 2, measured: the whole outline was in frame only until f76, where the face was still 0.66 opaque; it was half transparent at f78, when its top and bottom already touched the frame. The push accelerates, so the frames with a whole and large outline are few. The tunnel shares the face's ramp, so a face more than half opaque hides it (see the 1 Dec lesson on windows).

**Fix:** Open the window while the mark is mid-size and the camera is slow (before the push accelerates), over ~1 s; make the inside differ in value or depth from the face (a darker mouth, a lit target).

**Check that now catches it:** Per frame, the non-black extent (rows/cols) against the face's alpha: there must be >= ~12 frames where the outline is entirely in frame and alpha <= 0.5; a zero-context critic must name a window unprompted.

**Evidence:** productions/micaf_ident01/stages/blocking/B_v02/BLOCKING_B_V02_REPORT.md (critic checks), render1/review/critic_1.md, review/critic_2.md
