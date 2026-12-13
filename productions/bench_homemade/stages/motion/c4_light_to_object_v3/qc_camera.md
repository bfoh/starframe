# Camera path QC

Subject: `productions/bench_homemade/stages/motion/c4_light_to_object_v3/track.json`  
Created: 2026-11-20T23:09:03  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 9.302e-07 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-EASE-ENDS-START | 0.0002201 | <= 0.02 | PASS | move should start from rest |
| CAM-EASE-ENDS-END | 0 | <= 0.02 | PASS | move should land at rest |
| CAM-CROSSING | 12.52 | >= 7.0 | PASS | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |

## Notes

- path length 0.867, max speed 0.262/s, max view rotation 1.91 deg/s
