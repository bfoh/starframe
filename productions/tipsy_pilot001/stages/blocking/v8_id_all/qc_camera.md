# Camera path QC

Subject: `productions/tipsy_pilot001/stages/blocking/v8_id_all/track.json`  
Created: 2026-11-21T20:49:14  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 2.304e-05 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-EASE-ENDS-START | 0.1 | <= 0.02 | FAIL | move should start from rest |
| CAM-EASE-ENDS-END | 5.362e-05 | <= 0.02 | PASS | move should land at rest |
| CAM-CROSSING | 1.391 | >= 7.0 | WARN | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |
| HORIZON-MONO | 0 item(s) | empty None | PASS | horizon should move up on screen without reversing (reads as hesitation) |
| HORIZON-VISIBLE | 0.4226 | >= 0.6 | WARN | the horizon is the anchor of an ascent: keep it in frame most of the shot |

## Notes

- path length 67.164, max speed 27.321/s, max view rotation 53.02 deg/s
