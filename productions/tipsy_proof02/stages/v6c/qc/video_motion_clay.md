# Video motion & continuity (pixel-based)

Subject: `productions/tipsy_proof02/stages/v6c/PROOF02_v6c_CLAY_7S_24FPS.mp4`  
Created: 2026-11-22T03:00:43  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| VID-PAN-SPEED | 40.39 | <= 14.3 | WARN | RED rule of thumb: <= 1 frame width per 7 s (14.3 %W/s) at 24 fps |
| VID-PAN-KICK | 10 item(s): [23, 32, 33, 51, 54, 83] | empty None | WARN | global motion changes speed abruptly (bump / hitch) |
| VID-JITTER | 0.006 | <= 0.05 | PASS | share of frames where small motion reverses direction (hunting / shake) |
| VID-CUT-LUMA | 0 item(s) | empty None | PASS | brightness jump > 0.15 across a cut reads as a continuity break (unless intended) |
| VID-POPS | 0 item(s) | empty None | PASS | one-frame change spikes that are not cuts: pops, flicker, missing frames |

## Notes

- 168 frames analysed at 192px; cuts at frames []; cut luma: []
