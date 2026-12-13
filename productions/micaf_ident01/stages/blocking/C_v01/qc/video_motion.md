# Video motion & continuity (pixel-based)

Subject: `blocking_C_v01.mp4`  
Created: 2026-12-04T00:57:18  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| VID-PAN-SPEED | 4.04 | <= 14.3 | PASS | RED rule of thumb: <= 1 frame width per 7 s (14.3 %W/s) at 24 fps |
| VID-PAN-KICK | 0 item(s) | empty None | PASS | global motion changes speed abruptly (bump / hitch) |
| VID-JITTER | 0 | <= 0.05 | PASS | share of frames where small motion reverses direction (hunting / shake) |
| VID-CUT-LUMA | 1 item(s): [{'frame': 53, 'before': 0.134, 'after': 0.367, 'jump': 0.234}] | empty None | WARN | brightness jump > 0.15 across a cut reads as a continuity break (unless intended) |
| VID-POPS | 0 item(s) | empty None | PASS | one-frame change spikes that are not cuts: pops, flicker, missing frames |

## Notes

- 360 frames analysed at 192px; cuts at frames [53, 82, 115, 142, 166, 183]; cut luma: [{"frame": 53, "before": 0.134, "after": 0.367, "jump": 0.234}, {"frame": 82, "before": 0.281, "after": 0.205, "jump": -0.076}, {"frame": 115, "before": 0.21, "after": 0.281, "jump": 0.07}, {"frame": 142, "before": 0.246, "after": 0.208, "jump": -0.037}, {"frame": 166, "before": 0.172, "after": 0.298, "jump": 0.126}, {"frame": 183, "before": 0.176, "after": 0.203, "jump": 0.028}]
