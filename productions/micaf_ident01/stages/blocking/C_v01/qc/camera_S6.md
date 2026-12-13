# Camera path QC

Subject: `tracks/cam_S6.json`  
Created: 2026-12-04T00:57:09  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 1.13e-06 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-CROSSING | 6.738e+05 | >= 7.0 | PASS | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |
| SUBJ-IN-FRAME | 17 item(s): [166, 167, 168, 169, 170, 171] | empty None | FAIL | subject leaves the frame |
| SUBJ-IN-SAFE | 17 item(s): [166, 167, 168, 169, 170, 171] | empty None | FAIL | subject centre outside the 90 % safe box |

## Notes

- path length 0.045, max speed 0.068/s, max view rotation 0.00 deg/s
