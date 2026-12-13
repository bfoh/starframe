# Letter arrival QC

Subject: `productions/bench_homemade/stages/motion/c1_letter_arrival_v3/track.json`  
Created: 2026-11-20T21:18:43  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LA-LOCK-ON-TIME | 0 | <= 0.0005 | PASS | seated by its planned lock frame (worst G00) |
| LA-NO-DRIFT | 0 | <= 1e-05 | PASS | no motion after lock (worst G00) |
| LA-OVERSHOOT | 0 | <= 0.0002 | PASS | never passes the seat: kerning gaps are millimetres (worst G00) |
| LA-SEAT-DIRECTION | 14.83 | <= 35.0 | PASS | sets down onto the baseline (worst G18) |
| LA-LANDING-DEPTH | 9.4e-05 | <= 0.002 | PASS | no zoom while seating (worst G15) |
| LA-BASELINE-DIP | 0 | >= -0.0002 | PASS | never sinks below its seat (worst G00) |
| LA-DECEL-SHARE | 0.792 | >= 0.55 | PASS | most of the move is braking (worst G03) |
| LA-SCREEN-TRAVEL | 0.0522 | >= 0.08 | WARN | visible travel in the frame, not a depth fade (worst G21) |
| LA-PEAK-SCREEN-SPEED | 0.026 | <= 0.05 | PASS | readable at 24 fps (worst G00) |
| LA-ORDER | 0 item(s) | empty None | PASS | letters seat in reading order |
| LA-VISIBLE-GROWTH | 0.2138 | >= 0.15 | PASS | the approach in depth is SEEN, not hidden behind the gate (worst G21; practice value) |
| LA-PREROLL | 0.02 | <= 0.02 | PASS | no letter waits visibly before it moves (worst G03) |
| LA-HOLD | 1.583 | >= 1.5 | PASS | the resolved logo holds still long enough to read |

## Notes

- Per letter (name: lock planned/measured, decel share, screen travel, seat angle): G00: 44/44, 0.79, 0.179, 9.8; G02: 49/49, 0.79, 0.148, 9.9; G06: 54/54, 0.79, 0.154, 9.8; G11: 58/58, 0.79, 0.124, 9.9; G16: 62/62, 0.79, 0.128, 9.8; G20: 65/65, 0.79, 0.100, 9.9; G22: 69/69, 0.79, 0.104, 9.8; G25: 72/72, 0.79, 0.082, 9.9; G03: 82/82, 0.79, 0.110, 14.7; G05: 84/84, 0.79, 0.088, 14.8; G07: 86/86, 0.79, 0.099, 14.7; G10: 89/89, 0.79, 0.078, 14.8; G12: 91/91, 0.79, 0.088, 14.7; G15: 93/93, 0.79, 0.069, 14.8; G17: 95/95, 0.79, 0.077, 14.7; G18: 97/97, 0.79, 0.061, 14.8; G19: 100/100, 0.79, 0.069, 14.7; G21: 102/102, 0.79, 0.052, 14.8; G23: 104/104, 0.79, 0.059, 14.7
