# Camera path QC

Subject: `tracks/cam_S4.json`  
Created: 2026-12-04T00:57:07  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 3.143e-06 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-CROSSING | 1.083e+05 | >= 7.0 | PASS | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |
| SUBJ-IN-FRAME | 0 item(s) | empty None | PASS | subject leaves the frame |
| SUBJ-IN-SAFE | 0 item(s) | empty None | PASS | subject centre outside the 90 % safe box |

## Notes

- CAM-ANG-KICK: view rotation never exceeds 0.0005 deg/s (< 0.05 deg/s, sub-pixel): spike frames [117, 121, 132, 138] are float noise, ignored
- path length 0.202, max speed 0.187/s, max view rotation 0.00 deg/s
