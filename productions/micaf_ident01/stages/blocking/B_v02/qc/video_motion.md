# Video motion & continuity (pixel-based)

Subject: `blocking_B_v02.mp4`  
Created: 2026-12-04T03:59:17  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| VID-PAN-SPEED | 44.55 | <= 14.3 | WARN | RED rule of thumb: <= 1 frame width per 7 s (14.3 %W/s) at 24 fps |
| VID-PAN-KICK | 3 item(s): [2, 72, 79] | empty None | WARN | global motion changes speed abruptly (bump / hitch) |
| VID-JITTER | 0.0028 | <= 0.05 | PASS | share of frames where small motion reverses direction (hunting / shake) |
| VID-CUT-LUMA | 0 item(s) | empty None | PASS | brightness jump > 0.15 across a cut reads as a continuity break (unless intended) |
| VID-POPS | 0 item(s) | empty None | PASS | one-frame change spikes that are not cuts: pops, flicker, missing frames |

## Notes

- 360 frames analysed at 192px; cuts at frames [89]; cut luma: [{"frame": 89, "before": 0.467, "after": 0.511, "jump": 0.044}]
