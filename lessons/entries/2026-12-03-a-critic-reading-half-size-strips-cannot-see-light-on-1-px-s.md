---
title: A critic reading half-size strips cannot see light on 1-px strands: give it every frame of the stretch at full size
date: 2026-12-03
discipline: qc
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF blocking v13: critic 13 read the review strips (cells about 160x90) and reported that single strands and the light packets on them could not be resolved; it judged the light from banding and thumbnails, and two of its claims about the light were refuted by measurement.

**Cause (verified):** review_pack's strips halve the 320x180 frame, so 1-px strands and 3-px packet heads fall below one pixel. In v14 the same critic brief plus review/act_full (every frame of seven stretches at full size, x2 nearest) let critic 14 follow single strands, measure the turn's angles frame by frame and read the point's height per frame.

**Fix:** When the question is about fine detail (thin lines, light along them), add full-size consecutive frames of the stretches in question to the critic's folder and name them in its prompt; still judge speed and life at normal speed.

**Check that now catches it:** Critic 14's report cites act_full frames for strand-level observations (productions/micaf_ident01/stages/blocking/v14/review/critic_1.md).

**Evidence:** productions/micaf_ident01/stages/blocking/v13/review/critic_1.md; v14/review/critic_1.md
