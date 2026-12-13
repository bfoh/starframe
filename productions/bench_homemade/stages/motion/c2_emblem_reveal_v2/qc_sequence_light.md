# Sequence light QC

Subject: `productions/bench_homemade/stages/motion/c2_emblem_reveal_v2/frames`  
Created: 2026-11-20T22:18:46  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SEQ-CLIP | 0.02113 | <= 0.001 | FAIL | worst frame f87 (2.11 % of pixels) |
| SEQ-LEGIBLE | 0.5289 | >= 0.25 | PASS | dimmest frame in f30-f144: f139 (p99.9 luma) |
| SEQ-SETTLE | 0 | <= 0.002 | PASS | largest mean-luma step from f145 |

## Notes

- 180 frames f1-f180; p99.9 luma range 0.529-1.000
