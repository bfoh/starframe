# Letter arrival QC

Subject: `productions/bench_homemade/stages/motion/c1_letter_arrival_v6/track.json`  
Created: 2026-11-21T00:00:22  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LA-LOCK-ON-TIME | 0 | <= 0.0005 | PASS | seated by its planned lock frame (worst G00) |
| LA-NO-DRIFT | 0 | <= 1e-05 | PASS | no motion after lock (worst G00) |
| LA-OVERSHOOT | 0 | <= 0.0002 | PASS | never passes the seat: kerning gaps are millimetres (worst G00) |
| LA-SEAT-DIRECTION | 3.69 | <= 35.0 | PASS | sets down onto the baseline (worst G05) |
| LA-LANDING-DEPTH | 0.000118 | <= 0.002 | PASS | no zoom while seating (worst G21) |
| LA-BASELINE-DIP | 0 | >= -0.0002 | PASS | never sinks below its seat (worst G00) |
| LA-DECEL-SHARE | 0.786 | >= 0.55 | PASS | most of the move is braking (worst G03) |
| LA-SCREEN-TRAVEL | 0.0092 | >= 0.08 | WARN | visible travel in the frame, not a depth fade (worst G23) |
| LA-PEAK-SCREEN-SPEED | 0.0154 | <= 0.05 | PASS | readable at 24 fps (worst G02) |
| LA-ORDER | 0 item(s) | empty None | PASS | letters seat in reading order |
| LA-VISIBLE-GROWTH | 0.1931 | >= 0.15 | PASS | the approach in depth is SEEN, not hidden behind the gate (worst G23; practice value) |
| LA-EMERGE | 7 | >= 6 | PASS | frames from 10 % to 90 % visible: comes out of darkness, does not pop (worst G00; practice value, v3/v4 0-1 frames) |
| LA-SLIDE | 0.007 | <= 0.02 | PASS | largest screen offset from its seat while visible, render camera, frame widths (worst G25); warn: a sideways arrival can be a design choice |
| LA-PREROLL | 0 | <= 0.02 | PASS | no letter waits visibly before it moves (worst G00) |
| LA-HOLD | 1.583 | >= 1.5 | PASS | the resolved logo holds still long enough to read |

## Notes

- Per letter (name: lock planned/measured, decel share, screen travel, seat angle): G00: 44/44, 0.79, 0.065, 1.1; G02: 49/49, 0.79, 0.077, 1.4; G06: 54/54, 0.79, 0.065, 1.1; G11: 58/58, 0.79, 0.075, 1.4; G16: 62/62, 0.79, 0.063, 1.1; G20: 65/65, 0.79, 0.073, 1.4; G22: 69/69, 0.79, 0.059, 1.1; G25: 72/72, 0.79, 0.067, 1.4; G03: 86/86, 0.79, 0.020, 2.9; G05: 88/88, 0.79, 0.023, 3.7; G07: 90/90, 0.79, 0.018, 2.9; G10: 93/93, 0.79, 0.019, 3.7; G12: 95/95, 0.79, 0.015, 2.9; G15: 97/97, 0.79, 0.016, 3.7; G17: 99/99, 0.79, 0.013, 2.9; G18: 101/101, 0.79, 0.014, 3.7; G19: 104/104, 0.79, 0.011, 2.9; G21: 106/106, 0.79, 0.011, 3.7; G23: 108/108, 0.79, 0.009, 2.9
