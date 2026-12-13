# Emblem geometry views (orthographic face classes)

Subject: `productions/bench_homemade/stages/motion/c2_emblem_reveal_v1/views`  
Created: 2026-11-20T19:08:39  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| VIEW-COVERAGE | {} | empty None | PASS | every view shows the subject (0.5-95 % of the frame); an empty or blank view makes the other checks meaningless |
| VIEW-FRONT-WALLS | 0.05895 | <= 0.005 | FAIL | front faces coplanar, nothing leaks round the edge |
| VIEW-REAR-MIRROR | 0.9821 | >= 0.99 | FAIL | the rear is the mirror of the front: nothing missing or hanging off |
| VIEW-REAR-FINISH | 0.957 | >= 0.9 | PASS | a designed, bevelled back |
| VIEW-3Q-THICKNESS | 0.4093 | in [0.05, 0.4] | WARN | thickness reads at three-quarter without becoming a slab (design range) |
| VIEW-SIDE-PROFILE | 0.137 | >= 0.08 | PASS | not a paper-thin cut-out |

## Notes

- class shares front/wall/back: front view [0.941, 0.059, 0.0], three-quarter [0.591, 0.409, 0.0], rear [0.0, 0.043, 0.957]
