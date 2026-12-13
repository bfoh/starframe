# Object motion QC

Subject: `tracks/pieces.json`  
Created: 2026-12-04T00:57:15  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MOT-FINAL-POS:Bridge | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:Bridge | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:Bridge | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:Bridge | 0 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |

## Notes

- settle frames (within 1 % of travel): {"Bridge": 175}
