---
title: Size change after recognition is set by the retreat speed at recognition, not by the end framing alone
date: 2026-11-22
discipline: camera
cause_status: suspected
production: tipsy_proof02
---
**Symptom:** v5: the word shrank from 0.949 to 0.784 of frame width after all letters entered (17 %, 11 % in the first 8 frames), against the Director's 'Do not create a dramatic change in letter size immediately after recognition'.

**Cause (suspected):** The last letter entered while the camera was still retreating at ~0.5/s log-rate; stopping that retreat takes a long 'stopping distance' in scale. Plan-only evidence (camera_plan framing), not yet viewed at 24 fps.

**Fix:** v6c decelerates the retreat before the last letter enters and lets the Y enter through the lateral arc and the last of the heading turn; hero at 4.75 H (word 0.866 W). Plan MEASURED: shrink after all-in 7.1 %; proxy LEG-FIRST f269.

**Check that now catches it:** eval_path.py: 'shrink after all-in' and front-distance log-rate peak; then the 960x540 clay at normal speed.

**Evidence:** productions/tipsy_proof02/scripts/eval_path.py; camera/v6c/camera_plan.json
