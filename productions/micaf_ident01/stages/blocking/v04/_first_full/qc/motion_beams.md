# Object motion QC

Subject: `track_beams.json`  
Created: 2026-12-01T06:04:05  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MOT-FINAL-POS:Beam_R_042 | 9.313e-10 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:Beam_R_042 | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:Beam_R_042 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-FINAL-POS:Beam_O_056 | 1.63e-09 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:Beam_O_056 | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:Beam_O_056 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-FINAL-POS:Beam_R_029 | 2.981e-08 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:Beam_R_029 | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:Beam_R_029 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-FINAL-POS:Beam_O_015 | 2.245e-08 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:Beam_O_015 | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:Beam_O_015 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |

## Notes

- settle frames (within 1 % of travel): {"Beam_R_042": 204, "Beam_O_056": 213, "Beam_R_029": 219, "Beam_O_015": 228}
