# Letter arrival QC

Subject: `productions/bench_homemade/stages/blocking/c1_letter_arrival_build_bad/track.json`  
Created: 2026-11-20T17:39:07  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LA-LOCK-ON-TIME | 0.09543 | <= 0.0005 | FAIL | seated by its planned lock frame (worst G02) |
| LA-NO-DRIFT | 0.09543 | <= 1e-05 | FAIL | no motion after lock (worst G02) |
| LA-OVERSHOOT | 0.06146 | <= 0.0002 | FAIL | never passes the seat: kerning gaps are millimetres (worst G02) |
| LA-SEAT-DIRECTION | 90 | <= 35.0 | FAIL | sets down onto the baseline (worst G22) |
| LA-LANDING-DEPTH | 0.2362 | <= 0.002 | FAIL | no zoom while seating (worst G20) |
| LA-BASELINE-DIP | -0 | >= -0.0002 | PASS | never sinks below its seat (worst G11) |
| LA-DECEL-SHARE | 0.5 | >= 0.55 | FAIL | most of the move is braking (worst G00) |
| LA-SCREEN-TRAVEL | 0.0073 | >= 0.08 | WARN | visible travel in the frame, not a depth fade (worst G17) |
| LA-PEAK-SCREEN-SPEED | 0.0036 | <= 0.05 | PASS | readable at 24 fps (worst G25) |
| LA-ORDER | 0 item(s) | empty None | PASS | letters seat in reading order |
| LA-HOLD | 0.042 | >= 1.5 | FAIL | the resolved logo holds still long enough to read |

## Notes

- Per letter (name: lock planned/measured, decel share, screen travel, seat angle): G00: 22/68, 0.50, 0.024, 90.0; G02: 27/73, 0.50, 0.022, 90.0; G06: 32/78, 0.50, 0.013, 90.0; G11: 36/82, 0.50, 0.011, 90.0; G16: 40/86, 0.50, 0.010, 90.0; G20: 43/89, 0.50, 0.018, 90.0; G22: 47/93, 0.50, 0.020, 90.0; G25: 50/96, 0.50, 0.031, 90.0; G03: 70/111, 0.50, 0.011, 90.0; G05: 72/113, 0.50, 0.012, 90.0; G07: 74/115, 0.50, 0.009, 90.0; G10: 77/118, 0.50, 0.010, 90.0; G12: 79/120, 0.50, 0.007, 90.0; G15: 81/122, 0.50, 0.009, 90.0; G17: 83/124, 0.50, 0.007, 90.0; G18: 85/126, 0.50, 0.010, 90.0; G19: 88/129, 0.50, 0.009, 90.0; G21: 90/131, 0.50, 0.012, 90.0; G23: 92/133, 0.50, 0.011, 90.0
