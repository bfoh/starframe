# Camera path QC

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematography/handoff_naive/track.json`  
Created: 2026-11-20T18:31:02  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 2 item(s): [72, 73] | empty None | FAIL | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 2 item(s): [72, 73] | empty None | FAIL | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 6.583e-06 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-EASE-ENDS-START | 0.0001787 | <= 0.02 | PASS | move should start from rest |
| CAM-EASE-ENDS-END | 1.33e-05 | <= 0.02 | PASS | move should land at rest |
| CAM-CROSSING | 6.666 | >= 7.0 | WARN | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |
| SUBJ-IN-FRAME | 0 item(s) | empty None | PASS | subject leaves the frame |
| SUBJ-IN-SAFE | 0 item(s) | empty None | PASS | subject centre outside the 90 % safe box |
| PARALLAX-CROSSING | 12.58 | >= 7.0 | PASS | static layers crossing the frame faster than 1 width per 7 s judder like a fast pan (RED rule applied to screen motion; foreground layers are expected to be faster) |

## Notes

- layer MidPost04: max 7.89 %W/s, crossing 12.68 s (192 frames in frame)
- layer FarPost06: max 7.95 %W/s, crossing 12.58 s (192 frames in frame)
- path length 6.590, max speed 1.217/s, max view rotation 9.82 deg/s
