# Camera path QC

Subject: `tracks/cam_readable+push.json`  
Created: 2026-12-04T08:47:50  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 0 | <= 0.5 | PASS | unintended roll tilts the horizon |
| SUBJ-IN-FRAME | 1 item(s): [112] | empty None | FAIL | subject leaves the frame |
| SUBJ-IN-SAFE | 1 item(s): [112] | empty None | FAIL | subject centre outside the 90 % safe box |

## Notes

- path length 3.157, max speed 2.200/s, max view rotation 0.00 deg/s
