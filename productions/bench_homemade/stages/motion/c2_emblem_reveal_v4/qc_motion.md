# Object motion QC

Subject: `productions/bench_homemade/stages/motion/c2_emblem_reveal_v4/track.json`  
Created: 2026-11-20T21:36:51  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MOT-FINAL-POS:roof | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:roof | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:roof | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:roof | 0.643 | <= 0.5 | WARN | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:chimney | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:chimney | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:chimney | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:chimney | 0.532 | <= 0.5 | WARN | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:side_arc | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:side_arc | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:side_arc | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:side_arc | 0.494 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:reel | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:reel | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:reel | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:reel | 0.382 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:play | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:play | 6.83e-06 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:play | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:play | 0.489 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |

## Notes

- settle frames (within 1 % of travel): {"roof": 127, "chimney": 127, "side_arc": 127, "reel": 127, "play": 127}
