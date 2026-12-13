# Camera path QC

Subject: `MC_A_sculptural_discovery/scene/track_v2.json`  
Created: 2026-11-22T10:53:13  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 9.254e-06 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-EASE-ENDS-START | 0.0001531 | <= 0.02 | PASS | move should start from rest |
| CAM-EASE-ENDS-END | 0 | <= 0.02 | PASS | move should land at rest |
| CAM-CROSSING | 5.17 | >= 7.0 | WARN | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |
| SUBJ-IN-FRAME | 44 item(s): [1, 2, 3, 4, 5, 6] | empty None | FAIL | subject leaves the frame |
| SUBJ-IN-SAFE | 46 item(s): [1, 2, 3, 4, 5, 6] | empty None | FAIL | subject centre outside the 90 % safe box |

## Notes

- path length 15.925, max speed 6.391/s, max view rotation 9.37 deg/s
