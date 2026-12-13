# Camera path QC

Subject: `stages/wb/B4_clay/track.json`  
Created: 2026-11-22T05:48:01  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 1.921e-06 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-CROSSING | 7.06 | >= 7.0 | PASS | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |

## Notes

- path length 167.047, max speed 38.976/s, max view rotation 6.86 deg/s
