# Emblem geometry views (orthographic face classes)

Subject: `productions/bench_homemade/stages/motion/c2_emblem_reveal_v3/views`  
Created: 2026-11-20T20:29:49  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| VIEW-COVERAGE | {} | empty None | PASS | every view shows the subject (0.1-95 % of the frame); an empty or blank view makes the other checks meaningless |
| VIEW-FRONT-WALLS | 0 | <= 0.005 | PASS | front faces coplanar, nothing leaks round the edge |
| VIEW-REAR-MIRROR | 0.9929 | >= 0.99 | PASS | the rear is the mirror of the front: nothing missing or hanging off |
| VIEW-REAR-FINISH | 1 | >= 0.9 | PASS | a designed, bevelled back |
| VIEW-3Q-THICKNESS | 0.3959 | in [0.05, 0.4] | PASS | thickness reads at three-quarter without becoming a slab (design range) |
| VIEW-SIDE-PROFILE | 0.137 | >= 0.08 | PASS | not a paper-thin cut-out |

## Notes

- class shares front/wall/back: front view [1.0, 0.0, 0.0], three-quarter [0.604, 0.396, 0.0], rear [0.0, 0.0, 1.0]
