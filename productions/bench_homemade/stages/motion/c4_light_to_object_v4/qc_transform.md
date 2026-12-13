# Light-to-object transformation QC

Subject: `productions/bench_homemade/stages/motion/c4_light_to_object_v4/frames`  
Created: 2026-11-20T23:51:02  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| TX-SOLID-MONOTONIC | 0 | >= -1e-09 | PASS | metal never turns back into light |
| TX-DURATION | 2.5 | >= 2.0 | PASS | the transformation is seen, not hidden |
| TX-WHITEOUT | 0.0007 | <= 0.01 | PASS | worst frame f0111.png |
| TX-FLASH | 0.00227 | <= 0.03 | PASS | worst between f0032.png and next |
| TX-FLASH-SUBJECT | 0.05156 | <= 0.08 | PASS | worst subject-region jump between f0073.png and next (practice value) |
| TX-HOLD | 1.583 | >= 1.5 | PASS | still after the last change (frame 169) |
| TX-HOLD-STILL | 0 | <= 0.01 | PASS | mean abs frame difference during the hold |

## Notes

- solid share 5 % at frame 75, 95 % at 135; mean luma range 0.003-0.034
