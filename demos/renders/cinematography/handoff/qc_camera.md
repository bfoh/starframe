# Camera path QC

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematography/handoff/track.json`  
Created: 2026-11-20T18:30:21  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 7.88e-06 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-EASE-ENDS-START | 0.0001733 | <= 0.02 | PASS | move should start from rest |
| CAM-EASE-ENDS-END | 3.378e-05 | <= 0.02 | PASS | move should land at rest |
| CAM-CROSSING | 8.47 | >= 7.0 | PASS | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |
| SUBJ-IN-FRAME | 0 item(s) | empty None | PASS | subject leaves the frame |
| SUBJ-IN-SAFE | 0 item(s) | empty None | PASS | subject centre outside the 90 % safe box |
| PARALLAX-CROSSING | 12.63 | >= 7.0 | PASS | static layers crossing the frame faster than 1 width per 7 s judder like a fast pan (RED rule applied to screen motion; foreground layers are expected to be faster) |

## Notes

- layer MidPost04: max 7.92 %W/s, crossing 12.63 s (192 frames in frame)
- layer FarPost06: max 7.54 %W/s, crossing 13.25 s (192 frames in frame)
- path length 6.642, max speed 1.222/s, max view rotation 7.73 deg/s
