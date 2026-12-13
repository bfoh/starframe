# Video motion & continuity (pixel-based)

Subject: `blocking_E_v01.mp4`  
Created: 2026-12-04T15:59:15  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| VID-PAN-SPEED | 75.9 | <= 14.3 | WARN | RED rule of thumb: <= 1 frame width per 7 s (14.3 %W/s) at 24 fps |
| VID-PAN-KICK | 0 item(s) | empty None | PASS | global motion changes speed abruptly (bump / hitch) |
| VID-JITTER | 0.0023 | <= 0.05 | PASS | share of frames where small motion reverses direction (hunting / shake) |
| VID-CUT-LUMA | 3 item(s): [{'frame': 97, 'before': 0.33, 'after': 0.909, 'jump': 0.579}, {'frame': 169, 'before': 0.147, 'after': 0.303, 'jump': 0.156}, {'frame': 193, 'before': 0.366, 'after': 0.176, 'jump': -0.189}] | empty None | WARN | brightness jump > 0.15 across a cut reads as a continuity break (unless intended) |
| VID-POPS | 1 item(s): [96] | empty None | WARN | one-frame change spikes that are not cuts: pops, flicker, missing frames |

## Notes

- 432 frames analysed at 192px; cuts at frames [97, 169, 193]; cut luma: [{"frame": 97, "before": 0.33, "after": 0.909, "jump": 0.579}, {"frame": 169, "before": 0.147, "after": 0.303, "jump": 0.156}, {"frame": 193, "before": 0.366, "after": 0.176, "jump": -0.189}]
