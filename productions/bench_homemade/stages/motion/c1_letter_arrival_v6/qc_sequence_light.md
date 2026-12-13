# Sequence light QC

Subject: `productions/bench_homemade/stages/motion/c1_letter_arrival_v6/frames`  
Created: 2026-11-21T00:01:09  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SEQ-CLIP | 1.5e-05 | <= 0.001 | PASS | worst frame f12 (0.00 % of pixels) |
| SEQ-SETTLE | 0 | <= 0.002 | PASS | largest mean-luma step from f113 |

## Notes

- 150 frames f1-f150; p99.9 luma range 0.567-0.961
