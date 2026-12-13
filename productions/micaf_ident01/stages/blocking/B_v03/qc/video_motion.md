# Video motion & continuity (pixel-based)

Subject: `blocking_B_v03.mp4`  
Created: 2026-12-04T05:30:06  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| VID-PAN-SPEED | 44.56 | <= 14.3 | WARN | RED rule of thumb: <= 1 frame width per 7 s (14.3 %W/s) at 24 fps |
| VID-PAN-KICK | 1 item(s): [2] | empty None | WARN | global motion changes speed abruptly (bump / hitch) |
| VID-JITTER | 0 | <= 0.05 | PASS | share of frames where small motion reverses direction (hunting / shake) |
| VID-CUT-LUMA | 0 item(s) | empty None | PASS | brightness jump > 0.15 across a cut reads as a continuity break (unless intended) |
| VID-POPS | 0 item(s) | empty None | PASS | one-frame change spikes that are not cuts: pops, flicker, missing frames |

## Notes

- 360 frames analysed at 192px; cuts at frames [100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110]; cut luma: [{"frame": 100, "before": 0.131, "after": 0.139, "jump": 0.007}, {"frame": 101, "before": 0.133, "after": 0.144, "jump": 0.01}, {"frame": 102, "before": 0.135, "after": 0.15, "jump": 0.016}, {"frame": 103, "before": 0.139, "after": 0.159, "jump": 0.02}, {"frame": 104, "before": 0.144, "after": 0.165, "jump": 0.021}, {"frame": 105, "before": 0.15, "after": 0.173, "jump": 0.023}, {"frame": 106, "before": 0.159, "after": 0.183, "jump": 0.024}, {"frame": 107, "before": 0.165, "after": 0.199, "jump": 0.034}, {"frame": 108, "before": 0.173, "after": 0.209, "jump": 0.037}, {"frame": 109, "before": 0.183, "after": 0.205, "jump": 0.022}, {"frame": 110, "before": 0.199, "after": 0.202, "jump": 0.003}]
