# Camera path QC

Subject: `stages/track_v1.json`  
Created: 2026-11-22T11:58:21  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 1.804e-05 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-EASE-ENDS-START | 0.000353 | <= 0.02 | PASS | move should start from rest |
| CAM-EASE-ENDS-END | 0 | <= 0.02 | PASS | move should land at rest |
| CAM-CROSSING | 1.852 | >= 7.0 | WARN | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |
| SUBJ-IN-FRAME | 0 item(s) | empty None | PASS | subject leaves the frame |
| SUBJ-IN-SAFE | 0 item(s) | empty None | PASS | subject centre outside the 90 % safe box |
| PARALLAX-CROSSING | 2.984 | >= 7.0 | WARN | static layers crossing the frame faster than 1 width per 7 s judder like a fast pan (RED rule applied to screen motion; foreground layers are expected to be faster) |

## Notes

- layer T: max 16.56 %W/s, crossing 6.04 s (120 frames in frame)
- layer I: max 25.14 %W/s, crossing 3.98 s (120 frames in frame)
- layer P: max 29.45 %W/s, crossing 3.40 s (112 frames in frame)
- layer S: max 32.87 %W/s, crossing 3.04 s (86 frames in frame)
- layer Y: max 33.52 %W/s, crossing 2.98 s (71 frames in frame)
- path length 132.776, max speed 70.442/s, max view rotation 29.39 deg/s
