# V15 glint test (v06 scene, camera B, 320x180)

`diag/glint_test.py` scales Glint_mat's emission keys of the `_proof4` blend to peaks 10 (v05), 6 and 4 and renders
f285, 290, 295, 300, 309, 312, 315. Reference: f279 (before the glint). Spill = px changed by > 20 levels outside the
block's box (the PLAN-GLINT-SPILL rule); seen = frames with >= 60 px changed (the PLAN-GLINT-SEEN rule, sampled).

| peak | spill per frame (f285, 290, 295, 300, 309, 312, 315) | max | sampled frames seen |
|---|---|---|---|
| 10 (v05) | 14, 406, 51, 0, 0, 20, 243 | 406 | 5 of 7 |
| 6 | 0, 195, 0, 0, 0, 0, 84 | 195 | 5 of 7 |
| 4 | 0, 84, 0, 0, 0, 0, 14 | 84 | 3 of 7 |

MEASURED. Choice: GLINT_PEAK = 6 (spill halved, visibility kept in the samples). No peak tested meets the 30 px
limit; at 4 the glint begins to disappear. The spill is the compositor's glare (v05, VERIFIED), so the remaining
fix is a glare mask at look-dev, not a dimmer glint.
