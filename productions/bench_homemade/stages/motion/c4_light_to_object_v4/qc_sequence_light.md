# Sequence light QC

Subject: `productions/bench_homemade/stages/motion/c4_light_to_object_v4/frames`  
Created: 2026-11-20T23:52:15  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SEQ-MASK-AREA | 0.01333 | >= 0.001 | PASS | 1727 px of 129600 (alpha channel when it carries information) |
| SEQ-CLIP | 0.000702 | <= 0.001 | PASS | worst frame f111 (0.07 % of pixels) |

## Notes

- subject mean luma 0.003-0.825; halo peak 0.100 at f79
- 208 frames f1-f208; p99.9 luma range 0.005-0.962
