# Video motion & continuity (pixel-based)

Subject: `blocking_v12.mp4`  
Created: 2026-12-03T20:07:47  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| VID-PAN-SPEED | 188.2 | <= 14.3 | WARN | RED rule of thumb: <= 1 frame width per 7 s (14.3 %W/s) at 24 fps |
| VID-PAN-KICK | 2 item(s): [199, 419] | empty None | WARN | global motion changes speed abruptly (bump / hitch) |
| VID-JITTER | 0.0275 | <= 0.05 | PASS | share of frames where small motion reverses direction (hunting / shake) |
| VID-CUT-LUMA | 0 item(s) | empty None | PASS | brightness jump > 0.15 across a cut reads as a continuity break (unless intended) |
| VID-POPS | 0 item(s) | empty None | PASS | one-frame change spikes that are not cuts: pops, flicker, missing frames |

## Notes

- 436 frames analysed at 192px; cuts at frames [275]; cut luma: [{"frame": 275, "before": 0.02, "after": 0.019, "jump": -0.001}]
