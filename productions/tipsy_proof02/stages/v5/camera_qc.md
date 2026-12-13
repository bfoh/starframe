# Camera path QC

Subject: `productions/tipsy_proof02/stages/v5/id/track.json`  
Created: 2026-11-22T00:29:06  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 1.302e-05 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-CROSSING | 2.728 | >= 7.0 | WARN | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |
| PARALLAX-CROSSING | 1.114 | >= 7.0 | WARN | static layers crossing the frame faster than 1 width per 7 s judder like a fast pan (RED rule applied to screen motion; foreground layers are expected to be faster) |

## Notes

- layer T: max 30.30 %W/s, crossing 3.30 s (168 frames in frame)
- layer I: max 53.99 %W/s, crossing 1.85 s (168 frames in frame)
- layer P: max 89.75 %W/s, crossing 1.11 s (67 frames in frame)
- layer S: max 73.40 %W/s, crossing 1.36 s (56 frames in frame)
- layer Y: max 55.19 %W/s, crossing 1.81 s (47 frames in frame)
- path length 119.544, max speed 49.633/s, max view rotation 19.95 deg/s
