# Video motion & continuity (pixel-based)

Subject: `MC_A_sculptural_discovery/renders/motion_eevee_v2/f%04d.png`  
Created: 2026-11-22T10:53:35  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| VID-PAN-SPEED | 30.21 | <= 14.3 | WARN | RED rule of thumb: <= 1 frame width per 7 s (14.3 %W/s) at 24 fps |
| VID-PAN-KICK | 3 item(s): [35, 56, 69] | empty None | WARN | global motion changes speed abruptly (bump / hitch) |
| VID-JITTER | 0 | <= 0.05 | PASS | share of frames where small motion reverses direction (hunting / shake) |
| VID-CUT-LUMA | 0 item(s) | empty None | PASS | brightness jump > 0.15 across a cut reads as a continuity break (unless intended) |
| VID-POPS | 0 item(s) | empty None | PASS | one-frame change spikes that are not cuts: pops, flicker, missing frames |

## Notes

- 144 frames analysed at 192px; cuts at frames []; cut luma: []
