# Object motion QC

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/animation-motion/accel_settle_bad/track.json`  
Created: 2026-11-20T17:43:28  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MOT-FINAL-POS:Block | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:Block | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:Block | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-PENETRATION:Block | -0.05476 | >= -0.001 | FAIL | an overshoot must never push a solid through its support |
| MOT-HOVER:Block | 4 item(s): [1, 2, 3, 39] | empty None | FAIL | resting above the support reads as floating, not placed |
| MOT-DEPTH-SHARE:Block | 0.064 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |

## Notes

- settle frames (within 1 % of travel): {"Block": 41}
