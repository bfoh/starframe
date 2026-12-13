# Sequence light QC

Subject: `productions/bench_homemade/stages/motion/c2_emblem_reveal_v3/frames`  
Created: 2026-11-20T22:19:16  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SEQ-CLIP | 0.01875 | <= 0.001 | FAIL | worst frame f79 (1.88 % of pixels) |
| SEQ-LEGIBLE | 0.4937 | >= 0.25 | PASS | dimmest frame in f30-f144: f106 (p99.9 luma) |
| SEQ-SETTLE | 0 | <= 0.002 | PASS | largest mean-luma step from f145 |

## Notes

- 180 frames f1-f180; p99.9 luma range 0.494-1.000
