# Light-to-object transformation QC

Subject: `productions/bench_homemade/stages/motion/c4_light_to_object_v3/frames`  
Created: 2026-11-20T23:08:07  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| TX-SOLID-MONOTONIC | 0 | >= -1e-09 | PASS | metal never turns back into light |
| TX-DURATION | 2.5 | >= 2.0 | PASS | the transformation is seen, not hidden |
| TX-WHITEOUT | 0.00039 | <= 0.01 | PASS | worst frame f0084.png |
| TX-FLASH | 0.00138 | <= 0.03 | PASS | worst between f0035.png and next |
| TX-FLASH-SUBJECT | 0.02471 | <= 0.08 | PASS | worst subject-region jump between f0039.png and next (practice value) |
| TX-HOLD | 1.583 | >= 1.5 | PASS | still after the last change (frame 169) |
| TX-HOLD-STILL | 0 | <= 0.01 | PASS | mean abs frame difference during the hold |

## Notes

- solid share 5 % at frame 75, 95 % at 135; mean luma range 0.003-0.034
