# Camera path QC

Subject: `productions/tipsy_proof02/stages/v6c/id/track.json`  
Created: 2026-11-22T02:35:18  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 1.046e-05 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-CROSSING | 2.645 | >= 7.0 | WARN | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |
| PARALLAX-CROSSING | 1.083 | >= 7.0 | WARN | static layers crossing the frame faster than 1 width per 7 s judder like a fast pan (RED rule applied to screen motion; foreground layers are expected to be faster) |

## Notes

- layer T: max 14.38 %W/s, crossing 6.95 s (168 frames in frame)
- layer I: max 61.55 %W/s, crossing 1.62 s (152 frames in frame)
- layer P: max 92.36 %W/s, crossing 1.08 s (68 frames in frame)
- layer S: max 77.51 %W/s, crossing 1.29 s (53 frames in frame)
- layer Y: max 53.04 %W/s, crossing 1.89 s (45 frames in frame)
- path length 109.557, max speed 62.316/s, max view rotation 20.58 deg/s
