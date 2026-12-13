# Object motion QC

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/animation-motion/coordinated/track.json`  
Created: 2026-11-20T17:51:57  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MOT-FINAL-POS:Arc0 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:Arc0 | 5.123e-06 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:Arc0 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:Arc0 | 0.018 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:Arc1 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:Arc1 | 5.123e-06 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:Arc1 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:Arc1 | 0.028 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-FINAL-POS:Arc2 | 0 | <= 1e-05 | PASS | lock-up must land exactly |
| MOT-FINAL-ROT:Arc2 | 5.123e-06 | <= 0.01 | PASS | lock-up must land exactly |
| MOT-ACCEL-KICK:Arc2 | 0 item(s) | empty None | PASS | velocity jump outside a designed impact |
| MOT-DEPTH-SHARE:Arc2 | 0.018 | <= 0.5 | PASS | travel along the lens axis reads as a lift / scale change |
| MOT-ORDER | True | == True | PASS | settle frames {'Arc0': 44, 'Arc1': 56, 'Arc2': 66} must follow ['Arc0', 'Arc1', 'Arc2'] |
| MOT-CLEARANCE | 0.01323 | >= 0.005 | PASS | closest in motion: Arc0/Arc1 at frame 69 (final distance 13.01 mm; includes overshoot) |
| LAYOUT-CLEARANCE | 0 item(s) | empty None | PASS | pairs closer than 5.0 mm in the final layout (touching bevels / kerning) |

## Notes

- settle frames (within 1 % of travel): {"Arc0": 44, "Arc1": 56, "Arc2": 66}
