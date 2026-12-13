# Sequence light QC

Subject: `productions/bench_homemade/stages/motion/c2_emblem_reveal_v4/frames`  
Created: 2026-11-20T23:00:33  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SEQ-CLIP | 8e-06 | <= 0.001 | PASS | worst frame f127 (0.00 % of pixels) |
| SEQ-LEGIBLE | 0.0652 | >= 0.25 | FAIL | dimmest frame in f30-f144: f75 (p99.9 luma) |
| SEQ-SETTLE | 0 | <= 0.002 | PASS | largest mean-luma step from f145 |

## Notes

- 180 frames f1-f180; p99.9 luma range 0.065-0.840
