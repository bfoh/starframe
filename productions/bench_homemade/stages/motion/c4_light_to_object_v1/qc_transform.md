# Light-to-object transformation QC

Subject: `productions/bench_homemade/stages/motion/c4_light_to_object_v1/frames`  
Created: 2026-11-20T19:15:31  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| TX-SOLID-MONOTONIC | 0 | >= -1e-09 | PASS | metal never turns back into light |
| TX-DURATION | 2.5 | >= 2.0 | PASS | the transformation is seen, not hidden |
| TX-WHITEOUT | 0.00032 | <= 0.01 | PASS | worst frame f0084.png |
| TX-FLASH | 0.00319 | <= 0.03 | PASS | worst between f0037.png and next |
| TX-FLASH-SUBJECT | 0.03396 | <= 0.08 | PASS | worst subject-region jump between f0035.png and next (practice value) |
| TX-HOLD | 1.5 | >= 1.5 | PASS | still after the last change (frame 151) |
| TX-HOLD-STILL | 0 | <= 0.01 | PASS | mean abs frame difference during the hold |

## Notes

- solid share 5 % at frame 75, 95 % at 135; mean luma range 0.028-0.080
