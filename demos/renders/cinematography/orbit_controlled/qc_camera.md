# Camera path QC

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematography/orbit_controlled/track.json`  
Created: 2026-11-20T18:47:56  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 5.867e-06 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-EASE-ENDS-START | 9.592e-05 | <= 0.02 | PASS | move should start from rest |
| CAM-EASE-ENDS-END | 8.449e-05 | <= 0.02 | PASS | move should land at rest |
| CAM-CROSSING | 8.485 | >= 7.0 | PASS | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |
| SUBJ-IN-FRAME | 0 item(s) | empty None | PASS | subject leaves the frame |
| SUBJ-IN-SAFE | 0 item(s) | empty None | PASS | subject centre outside the 90 % safe box |

## Notes

- path length 3.397, max speed 0.943/s, max view rotation 7.72 deg/s
