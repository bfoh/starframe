# Video motion & continuity (pixel-based)

Subject: `blocking_v03.mp4`  
Created: 2026-11-30T22:06:03  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| VID-PAN-SPEED | 76.69 | <= 14.3 | WARN | RED rule of thumb: <= 1 frame width per 7 s (14.3 %W/s) at 24 fps |
| VID-PAN-KICK | 0 item(s) | empty None | PASS | global motion changes speed abruptly (bump / hitch) |
| VID-JITTER | 0.0306 | <= 0.05 | PASS | share of frames where small motion reverses direction (hunting / shake) |
| VID-CUT-LUMA | 0 item(s) | empty None | PASS | brightness jump > 0.15 across a cut reads as a continuity break (unless intended) |
| VID-POPS | 0 item(s) | empty None | PASS | one-frame change spikes that are not cuts: pops, flicker, missing frames |

## Notes

- 360 frames analysed at 192px; cuts at frames [181]; cut luma: [{"frame": 181, "before": 0.018, "after": 0.038, "jump": 0.02}]
