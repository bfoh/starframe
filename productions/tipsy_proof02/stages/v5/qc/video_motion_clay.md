# Video motion & continuity (pixel-based)

Subject: `productions/tipsy_proof02/stages/v5/PROOF02_v5_CLAY_7S_24FPS.mp4`  
Created: 2026-11-22T01:06:03  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| VID-PAN-SPEED | 59.77 | <= 14.3 | WARN | RED rule of thumb: <= 1 frame width per 7 s (14.3 %W/s) at 24 fps |
| VID-PAN-KICK | 6 item(s): [48, 49, 53, 60, 63, 64] | empty None | WARN | global motion changes speed abruptly (bump / hitch) |
| VID-JITTER | 0.0119 | <= 0.05 | PASS | share of frames where small motion reverses direction (hunting / shake) |
| VID-CUT-LUMA | 0 item(s) | empty None | PASS | brightness jump > 0.15 across a cut reads as a continuity break (unless intended) |
| VID-POPS | 0 item(s) | empty None | PASS | one-frame change spikes that are not cuts: pops, flicker, missing frames |

## Notes

- 168 frames analysed at 192px; cuts at frames []; cut luma: []
