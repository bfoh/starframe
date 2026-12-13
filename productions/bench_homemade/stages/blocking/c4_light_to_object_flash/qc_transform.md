# Light-to-object transformation QC

Subject: `productions/bench_homemade/stages/blocking/c4_light_to_object_flash/frames`  
Created: 2026-11-20T19:16:04  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| TX-SOLID-MONOTONIC | 0 | >= -1e-09 | PASS | metal never turns back into light |
| TX-DURATION | 0.042 | >= 2.0 | FAIL | the transformation is seen, not hidden |
| TX-WHITEOUT | 0.01542 | <= 0.01 | FAIL | worst frame f0101.png |
| TX-FLASH | 0.02619 | <= 0.03 | PASS | worst between f0102.png and next |
| TX-FLASH-SUBJECT | 0.203 | <= 0.08 | FAIL | worst subject-region jump between f0101.png and next (practice value) |
| TX-HOLD | 0 | >= 1.5 | FAIL | still after the last change (frame 149) |

## Notes

- solid share 5 % at frame 102, 95 % at 103; mean luma range 0.038-0.096
