# Camera path QC

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematography/closeup_reveal/track.json`  
Created: 2026-11-20T18:16:37  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 0 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-EASE-ENDS-START | 3.807e-05 | <= 0.02 | PASS | move should start from rest |
| CAM-EASE-ENDS-END | 0.0005664 | <= 0.02 | PASS | move should land at rest |
| CAM-CROSSING | 1.728e+05 | >= 7.0 | PASS | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |
| SUBJ-IN-FRAME | 0 item(s) | empty None | PASS | subject leaves the frame |
| SUBJ-IN-SAFE | 0 item(s) | empty None | PASS | subject centre outside the 90 % safe box |

## Notes

- CAM-ANG-KICK: view rotation never exceeds 0.00023 deg/s (< 0.05 deg/s, sub-pixel): spike frames [41, 45, 61, 99, 102, 103] are float noise, ignored
- path length 7.952, max speed 3.283/s, max view rotation 0.00 deg/s
