# Object motion QC

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/assembly/track.json`  
Created: 2026-11-20T19:19:31  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MOT-FINAL-POS:G00 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:G00 | 1.195e-05 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:G00 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:G00 | 1 | <= 0.5 | WARN | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:G01 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:G01 | 1.195e-05 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:G01 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:G01 | 0 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:G02 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:G02 | 1.195e-05 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:G02 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:G02 | 0 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:G03 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:G03 | 1.195e-05 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:G03 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:G03 | 0 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:G04 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:G04 | 1.195e-05 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:G04 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:G04 | 0 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:G05 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:G05 | 1.195e-05 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:G05 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:G05 | 0 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:G06 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:G06 | 1.195e-05 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:G06 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:G06 | 0 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:G07 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:G07 | 1.195e-05 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:G07 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:G07 | 0 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:G08 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:G08 | 1.195e-05 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:G08 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:G08 | 0 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:G09 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:G09 | 1.195e-05 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:G09 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:G09 | 0 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:G10 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:G10 | 1.195e-05 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:G10 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:G10 | 0 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-CLEARANCE | 0.00674 | >= 0.002 | PASS | closest in motion: G07/G08 at frame 90 (final distance 7.02 mm; includes overshoot) |
| LAYOUT-CLEARANCE | 0 item(s) | empty None | PASS | pairs closer than 2.0 mm in the final layout (touching bevels / kerning) |

## Notes

- settle frames (within 1 % of travel): {"G00": 48, "G01": 38, "G02": 58, "G03": 65, "G04": 71, "G05": 77, "G06": 81, "G07": 86, "G08": 89, "G09": 92, "G10": 95}
