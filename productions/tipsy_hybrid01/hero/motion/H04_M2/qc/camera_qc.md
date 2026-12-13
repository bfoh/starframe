# Camera path QC

Subject: `id/track.json`  
Created: 2026-11-22T19:03:31  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 2 item(s): [66, 67] | empty None | FAIL | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 2.763e-05 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-EASE-ENDS-START | 0.001105 | <= 0.02 | PASS | move should start from rest |
| CAM-EASE-ENDS-END | 0 | <= 0.02 | PASS | move should land at rest |
| CAM-CROSSING | 1.162 | >= 7.0 | WARN | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |
| SUBJ-IN-FRAME | 4 item(s): [32, 33, 34, 35] | empty None | FAIL | subject leaves the frame |
| SUBJ-IN-SAFE | 11 item(s): [28, 29, 30, 31, 32, 33] | empty None | FAIL | subject centre outside the 90 % safe box |

## Notes

- path length 199.121, max speed 53.703/s, max view rotation 56.36 deg/s
