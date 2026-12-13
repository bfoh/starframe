# Camera path QC

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematography/truck_alongside/track.json`  
Created: 2026-11-20T18:38:19  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CAM-ACCEL-KICK | 0 item(s) | empty None | PASS | isolated acceleration spike = velocity jump (mismatched keys, uneven path points) |
| CAM-STEP-JUMP | 0 item(s) | empty None | PASS | per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport |
| CAM-JERK-KICK | 0 item(s) | empty None | PASS | isolated jerk spike = acceleration jump (linear key meets eased key) |
| CAM-ANG-KICK | 0 item(s) | empty None | PASS | aim whips: the view direction changes speed abruptly |
| CAM-ROLL | 9.595e-07 | <= 0.5 | PASS | unintended roll tilts the horizon |
| CAM-EASE-ENDS-START | 5.674e-05 | <= 0.02 | PASS | move should start from rest |
| CAM-EASE-ENDS-END | 5.391e-05 | <= 0.02 | PASS | move should land at rest |
| SUBJ-IN-FRAME | 0 item(s) | empty None | PASS | subject leaves the frame |
| SUBJ-IN-SAFE | 0 item(s) | empty None | PASS | subject centre outside the 90 % safe box |
| PARALLAX-CROSSING | 1.766 | >= 7.0 | WARN | static layers crossing the frame faster than 1 width per 7 s judder like a fast pan (RED rule applied to screen motion; foreground layers are expected to be faster) |

## Notes

- layer Monolith: max 20.24 %W/s, crossing 4.94 s (51 frames in frame)
- layer NearStub03: max 56.64 %W/s, crossing 1.77 s (35 frames in frame)
- layer MidPost04: max 13.97 %W/s, crossing 7.16 s (120 frames in frame)
- layer FarPost06: max 8.70 %W/s, crossing 11.50 s (120 frames in frame)
- path length 7.000, max speed 2.017/s, max view rotation 0.00 deg/s
