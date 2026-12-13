# Video motion & continuity (pixel-based)

Subject: `review/previews/P03_B_clay_640x360.mp4`  
Created: 2026-11-22T05:48:04  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| VID-PAN-SPEED | 25.74 | <= 14.3 | WARN | RED rule of thumb: <= 1 frame width per 7 s (14.3 %W/s) at 24 fps |
| VID-PAN-KICK | 4 item(s): [83, 84, 111, 114] | empty None | WARN | global motion changes speed abruptly (bump / hitch) |
| VID-JITTER | 0 | <= 0.05 | PASS | share of frames where small motion reverses direction (hunting / shake) |
| VID-CUT-LUMA | 0 item(s) | empty None | PASS | brightness jump > 0.15 across a cut reads as a continuity break (unless intended) |
| VID-POPS | 0 item(s) | empty None | PASS | one-frame change spikes that are not cuts: pops, flicker, missing frames |

## Notes

- 168 frames analysed at 192px; cuts at frames []; cut luma: []
