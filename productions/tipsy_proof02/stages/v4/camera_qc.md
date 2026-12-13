# Camera path QC

Subject: `productions/tipsy_proof02/stages/v4/id/track.json`  
Created: 2026-11-21T23:58:14  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 9.327e-06 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-CROSSING | 2.773 | >= 7.0 | WARN | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |
| PARALLAX-CROSSING | 1.341 | >= 7.0 | WARN | static layers crossing the frame faster than 1 width per 7 s judder like a fast pan (RED rule applied to screen motion; foreground layers are expected to be faster) |

## Notes

- layer T: max 34.29 %W/s, crossing 2.92 s (52 frames in frame)
- layer I: max 35.43 %W/s, crossing 2.82 s (106 frames in frame)
- layer P: max 52.76 %W/s, crossing 1.90 s (168 frames in frame)
- layer S: max 74.57 %W/s, crossing 1.34 s (69 frames in frame)
- layer Y: max 35.49 %W/s, crossing 2.82 s (52 frames in frame)
- path length 119.616, max speed 48.159/s, max view rotation 19.63 deg/s
