# Video motion & continuity (pixel-based)

Subject: `blocking_v09.mp4`  
Created: 2026-12-02T20:07:59  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| VID-PAN-SPEED | 509.9 | <= 14.3 | WARN | RED rule of thumb: <= 1 frame width per 7 s (14.3 %W/s) at 24 fps |
| VID-PAN-KICK | 5 item(s): [158, 162, 165, 166, 192] | empty None | WARN | global motion changes speed abruptly (bump / hitch) |
| VID-JITTER | 0.025 | <= 0.05 | PASS | share of frames where small motion reverses direction (hunting / shake) |
| VID-CUT-LUMA | 0 item(s) | empty None | PASS | brightness jump > 0.15 across a cut reads as a continuity break (unless intended) |
| VID-POPS | 0 item(s) | empty None | PASS | one-frame change spikes that are not cuts: pops, flicker, missing frames |

## Notes

- 360 frames analysed at 192px; cuts at frames [199]; cut luma: [{"frame": 199, "before": 0.01, "after": 0.055, "jump": 0.045}]
