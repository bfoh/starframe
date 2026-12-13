# Video motion & continuity (pixel-based)

Subject: `blocking_B_v01.mp4`  
Created: 2026-12-04T01:46:29  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| VID-PAN-SPEED | 143.4 | <= 14.3 | WARN | RED rule of thumb: <= 1 frame width per 7 s (14.3 %W/s) at 24 fps |
| VID-PAN-KICK | 0 item(s) | empty None | PASS | global motion changes speed abruptly (bump / hitch) |
| VID-JITTER | 0.0111 | <= 0.05 | PASS | share of frames where small motion reverses direction (hunting / shake) |
| VID-CUT-LUMA | 0 item(s) | empty None | PASS | brightness jump > 0.15 across a cut reads as a continuity break (unless intended) |
| VID-POPS | 0 item(s) | empty None | PASS | one-frame change spikes that are not cuts: pops, flicker, missing frames |

## Notes

- 360 frames analysed at 192px; cuts at frames [159]; cut luma: [{"frame": 159, "before": 0.543, "after": 0.531, "jump": -0.012}]
