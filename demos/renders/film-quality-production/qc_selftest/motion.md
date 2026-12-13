# Video motion & continuity (pixel-based)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/film-quality-production/qc_selftest/defects.mp4`  
Created: 2026-11-20T17:11:13  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| VID-PAN-SPEED | 13.69 | <= 14.3 | PASS | RED rule of thumb: <= 1 frame width per 7 s (14.3 %W/s) at 24 fps |
| VID-PAN-KICK | 3 item(s): [72, 107, 108] | empty None | WARN | global motion changes speed abruptly (bump / hitch) |
| VID-JITTER | 0.0139 | <= 0.05 | PASS | share of frames where small motion reverses direction (hunting / shake) |
| VID-CUT-LUMA | 2 item(s): [{'frame': 49, 'before': 0.526, 'after': 0.0, 'jump': -0.526}, {'frame': 52, 'before': 0.0, 'after': 0.525, 'jump': 0.525}] | empty None | WARN | brightness jump > 0.15 across a cut reads as a continuity break (unless intended) |
| VID-POPS | 0 item(s) | empty None | PASS | one-frame change spikes that are not cuts: pops, flicker, missing frames |

## Notes

- 144 frames analysed at 192px; cuts at frames [49, 52, 131]; cut luma: [{"frame": 49, "before": 0.526, "after": 0.0, "jump": -0.526}, {"frame": 52, "before": 0.0, "after": 0.525, "jump": 0.525}, {"frame": 131, "before": 0.517, "after": 0.491, "jump": -0.026}]
