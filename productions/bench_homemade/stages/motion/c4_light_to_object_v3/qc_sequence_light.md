# Sequence light QC

Subject: `productions/bench_homemade/stages/motion/c4_light_to_object_v3/frames`  
Created: 2026-11-20T23:51:49  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SEQ-MASK-AREA | 0.01333 | >= 0.001 | PASS | 1727 px of 129600 (alpha channel when it carries information) |
| SEQ-CLIP | 0.000386 | <= 0.001 | PASS | worst frame f84 (0.04 % of pixels) |

## Notes

- subject mean luma 0.003-0.821; halo peak 0.099 at f73
- 208 frames f1-f208; p99.9 luma range 0.005-0.957
