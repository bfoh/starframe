# Camera path QC

Subject: `MC_B_monumental_camera/scene/track_linear.json`  
Created: 2026-11-22T10:37:18  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 1 item(s): [121] | empty None | FAIL | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 1 item(s): [121] | empty None | FAIL | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 2 item(s): [119, 123] | empty None | FAIL | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 2 item(s): [121, 122] | empty None | FAIL | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 2.26e-06 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-EASE-ENDS-START | 0.333 | <= 0.02 | FAIL | move should start from rest |
| CAM-EASE-ENDS-END | 0 | <= 0.02 | PASS | move should land at rest |
| CAM-CROSSING | 25.3 | >= 7.0 | PASS | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |
| HORIZON-MONO | 0 item(s) | empty None | PASS | horizon should move up on screen without reversing (reads as hesitation) |
| HORIZON-VISIBLE | 1 | >= 0.6 | PASS | the horizon is the anchor of an ascent: keep it in frame most of the shot |
| PARALLAX-CROSSING | 35.37 | >= 7.0 | PASS | static layers crossing the frame faster than 1 width per 7 s judder like a fast pan (RED rule applied to screen motion; foreground layers are expected to be faster) |

## Notes

- layer Far_00_L: max 2.61 %W/s, crossing 38.30 s (192 frames in frame)
- layer Far_00_R: max 2.63 %W/s, crossing 38.02 s (192 frames in frame)
- layer Far_01_L: max 2.76 %W/s, crossing 36.17 s (192 frames in frame)
- layer Far_01_R: max 2.83 %W/s, crossing 35.37 s (192 frames in frame)
- path length 32.386, max speed 8.104/s, max view rotation 2.91 deg/s
