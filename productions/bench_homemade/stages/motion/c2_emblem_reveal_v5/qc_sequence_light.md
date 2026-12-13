# Sequence light QC

Subject: `productions/bench_homemade/stages/motion/c2_emblem_reveal_v5/frames`  
Created: 2026-11-21T00:01:38  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SEQ-MASK-AREA | 0.02379 | >= 0.001 | PASS | 3083 px of 129600 (alpha channel when it carries information) |
| SEQ-CLIP | 8e-06 | <= 0.001 | PASS | worst frame f127 (0.00 % of pixels) |
| SEQ-LEGIBLE | 0.4942 | >= 0.25 | PASS | dimmest frame in f30-f144: f50 (p99.9 luma) |
| SEQ-SETTLE | 0 | <= 0.002 | PASS | largest mean-luma step from f145 |

## Notes

- subject mean luma 0.003-0.628; halo peak 0.025 at f81
- 180 frames f1-f180; p99.9 luma range 0.011-0.848
