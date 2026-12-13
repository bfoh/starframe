# Object motion QC

Subject: `track_beams.json`  
Created: 2026-12-03T00:46:49  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MOT-FINAL-POS:Beam_R_042 | 9.313e-10 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:Beam_R_042 | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:Beam_R_042 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-FINAL-POS:Beam_O_009 | 6.054e-09 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:Beam_O_009 | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:Beam_O_009 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-FINAL-POS:Beam_R_056 | 2.328e-10 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:Beam_R_056 | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:Beam_R_056 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-FINAL-POS:Beam_O_015 | 2.245e-08 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:Beam_O_015 | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:Beam_O_015 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |

## Notes

- settle frames (within 1 % of travel): {"Beam_R_042": 215, "Beam_O_009": 221, "Beam_R_056": 225, "Beam_O_015": 231}
