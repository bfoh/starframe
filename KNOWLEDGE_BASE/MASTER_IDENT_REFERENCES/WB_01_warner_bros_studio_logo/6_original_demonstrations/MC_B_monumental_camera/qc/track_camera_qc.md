# Camera path QC

Subject: `MC_B_monumental_camera/scene/track.json`  
Created: 2026-11-22T10:37:16  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 1 item(s): [186] | empty None | FAIL | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 2.479e-06 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-EASE-ENDS-START | 0 | <= 0.02 | PASS | move should start from rest |
| CAM-EASE-ENDS-END | 0.0002563 | <= 0.02 | PASS | move should land at rest |
| CAM-CROSSING | 15.14 | >= 7.0 | PASS | RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate |
| HORIZON-MONO | 0 item(s) | empty None | PASS | horizon should move up on screen without reversing (reads as hesitation) |
| HORIZON-VISIBLE | 1 | >= 0.6 | PASS | the horizon is the anchor of an ascent: keep it in frame most of the shot |
| PARALLAX-CROSSING | 43.72 | >= 7.0 | PASS | static layers crossing the frame faster than 1 width per 7 s judder like a fast pan (RED rule applied to screen motion; foreground layers are expected to be faster) |

## Notes

- layer Far_00_L: max 1.81 %W/s, crossing 55.23 s (192 frames in frame)
- layer Far_00_R: max 1.67 %W/s, crossing 59.79 s (192 frames in frame)
- layer Far_01_L: max 2.29 %W/s, crossing 43.72 s (192 frames in frame)
- layer Far_01_R: max 2.19 %W/s, crossing 45.57 s (192 frames in frame)
- path length 32.386, max speed 13.470/s, max view rotation 4.87 deg/s
