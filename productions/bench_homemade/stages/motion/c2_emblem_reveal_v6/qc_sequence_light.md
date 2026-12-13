# Sequence light QC

Subject: `productions/bench_homemade/stages/motion/c2_emblem_reveal_v6/frames`  
Created: 2026-11-21T00:01:46  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SEQ-MASK-AREA | 0.02379 | >= 0.001 | PASS | 3083 px of 129600 (alpha channel when it carries information) |
| SEQ-CLIP | 2.3e-05 | <= 0.001 | PASS | worst frame f139 (0.00 % of pixels) |
| SEQ-LEGIBLE | 0.4976 | >= 0.25 | PASS | dimmest frame in f30-f144: f74 (p99.9 luma) |
| SEQ-SETTLE | 0 | <= 0.002 | PASS | largest mean-luma step from f145 |

## Notes

- subject mean luma 0.002-0.634; halo peak 0.026 at f51
- 180 frames f1-f180; p99.9 luma range 0.004-0.850
