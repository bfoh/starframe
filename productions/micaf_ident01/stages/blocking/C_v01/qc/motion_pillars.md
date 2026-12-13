# Object motion QC

Subject: `tracks/pieces.json`  
Created: 2026-12-04T00:57:14  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MOT-FINAL-POS:RedPillar | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:RedPillar | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:RedPillar | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-PENETRATION:RedPillar | 0 | >= -0.001 | PASS | an overshoot must never push a solid through its support |
| MOT-HOVER:RedPillar | 0 item(s) | empty None | PASS | resting above the support reads as floating, not placed |
| MOT-DEPTH-SHARE:RedPillar | 0 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:OrangePillar | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:OrangePillar | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:OrangePillar | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-PENETRATION:OrangePillar | 0 | >= -0.001 | PASS | an overshoot must never push a solid through its support |
| MOT-HOVER:OrangePillar | 0 item(s) | empty None | PASS | resting above the support reads as floating, not placed |
| MOT-DEPTH-SHARE:OrangePillar | 0 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |

## Notes

- settle frames (within 1 % of travel): {"RedPillar": 174, "OrangePillar": 174}
