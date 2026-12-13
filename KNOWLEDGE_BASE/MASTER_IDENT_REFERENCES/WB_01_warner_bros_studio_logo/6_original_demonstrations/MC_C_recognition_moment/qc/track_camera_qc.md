# Camera path QC

Subject: `MC_C_recognition_moment/scene/track.json`  
Created: 2026-11-22T10:37:21  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 8.721e-06 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-EASE-ENDS-START | 0 | <= 0.02 | PASS | move should start from rest |
| CAM-EASE-ENDS-END | 2.325e-05 | <= 0.02 | PASS | move should land at rest |
| CAM-CROSSING | 2.739 | >= 7.0 | WARN | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |
| SUBJ-IN-FRAME | 21 item(s): [1, 2, 3, 4, 5, 6] | empty None | FAIL | subject leaves the frame |
| SUBJ-IN-SAFE | 31 item(s): [1, 2, 3, 4, 5, 6] | empty None | FAIL | subject centre outside the 90 % safe box |

## Notes

- path length 19.927, max speed 10.175/s, max view rotation 14.46 deg/s
