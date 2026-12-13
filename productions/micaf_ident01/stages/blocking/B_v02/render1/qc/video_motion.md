# Video motion & continuity (pixel-based)

Subject: `blocking_B_v02.mp4`  
Created: 2026-12-04T03:20:30  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| VID-PAN-SPEED | 102.8 | <= 14.3 | WARN | RED rule of thumb: <= 1 frame width per 7 s (14.3 %W/s) at 24 fps |
| VID-PAN-KICK | 1 item(s): [2] | empty None | WARN | global motion changes speed abruptly (bump / hitch) |
| VID-JITTER | 0.0028 | <= 0.05 | PASS | share of frames where small motion reverses direction (hunting / shake) |
| VID-CUT-LUMA | 4 item(s): [{'frame': 167, 'before': 0.363, 'after': 0.186, 'jump': -0.177}, {'frame': 168, 'before': 0.313, 'after': 0.122, 'jump': -0.19}, {'frame': 169, 'before': 0.252, 'after': 0.067, 'jump': -0.184}, {'frame': 170, 'before': 0.186, 'after': 0.028, 'jump': -0.158}] | empty None | WARN | brightness jump > 0.15 across a cut reads as a continuity break (unless intended) |
| VID-POPS | 0 item(s) | empty None | PASS | one-frame change spikes that are not cuts: pops, flicker, missing frames |

## Notes

- 360 frames analysed at 192px; cuts at frames [88, 89, 90, 167, 168, 169, 170]; cut luma: [{"frame": 88, "before": 0.489, "after": 0.476, "jump": -0.013}, {"frame": 89, "before": 0.488, "after": 0.468, "jump": -0.02}, {"frame": 90, "before": 0.483, "after": 0.463, "jump": -0.02}, {"frame": 167, "before": 0.363, "after": 0.186, "jump": -0.177}, {"frame": 168, "before": 0.313, "after": 0.122, "jump": -0.19}, {"frame": 169, "before": 0.252, "after": 0.067, "jump": -0.184}, {"frame": 170, "before": 0.186, "after": 0.028, "jump": -0.158}]
