# Object motion QC

Subject: `track_B.json`  
Created: 2026-11-30T20:40:01  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MOT-FINAL-POS:RedPillar | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:RedPillar | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:RedPillar | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:RedPillar | 0.3 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:OrangePillar | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:OrangePillar | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:OrangePillar | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:OrangePillar | 0.474 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:Bridge | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:Bridge | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:Bridge | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:Bridge | 0.912 | <= 0.5 | WARN | travel along the lens axis reads as a lift / scale change |
| MOT-ORDER | True | == True | PASS | settle frames {'RedPillar': 221, 'OrangePillar': 225, 'Bridge': 230} must follow ['RedPillar', 'OrangePillar', 'Bridge'] |
| MOT-CLEARANCE | 0.00492 | >= 0.0 | PASS | closest in motion: OrangePillar/Bridge at frame 218 (final distance 0.00 mm; includes overshoot) |
| LAYOUT-CLEARANCE | 2 item(s): ['RedPillar/Bridge 0.00 mm', 'OrangePillar/Bridge 0.00 mm'] | empty None | WARN | pairs closer than 2.0 mm in the final layout (touching bevels / kerning) |

## Notes

- settle frames (within 1 % of travel): {"RedPillar": 221, "OrangePillar": 225, "Bridge": 230}
