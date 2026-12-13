# Camera path QC

Subject: `productions/tipsy_proof02/stages/path_v6c/id/track.json`  
Created: 2026-11-22T01:41:53  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 1.046e-05 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-CROSSING | 2.645 | >= 7.0 | WARN | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |

## Notes

- path length 109.557, max speed 62.316/s, max view rotation 20.58 deg/s
