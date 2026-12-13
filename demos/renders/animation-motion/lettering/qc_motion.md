# Object motion QC

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/animation-motion/lettering/track.json`  
Created: 2026-11-20T17:47:45  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MOT-FINAL-POS:L0 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:L0 | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:L0 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:L0 | 0.138 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:L1 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:L1 | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:L1 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:L1 | 0.138 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:L2 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:L2 | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:L2 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:L2 | 0.138 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:L3 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:L3 | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:L3 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:L3 | 0.138 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:L4 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:L4 | 0 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:L4 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:L4 | 0.138 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-ORDER | True | == True | PASS | settle frames {'L0': 31, 'L1': 43, 'L2': 53, 'L3': 60, 'L4': 66} must follow ['L0', 'L1', 'L2', 'L3', 'L4'] |
| MOT-CLEARANCE | 0.01266 | >= 0.005 | PASS | closest in motion: L1/L2 at frame 44 (final distance 39.34 mm; includes overshoot) |
| LAYOUT-CLEARANCE | 0 item(s) | empty None | PASS | pairs closer than 5.0 mm in the final layout (touching bevels / kerning) |

## Notes

- settle frames (within 1 % of travel): {"L0": 31, "L1": 43, "L2": 53, "L3": 60, "L4": 66}
