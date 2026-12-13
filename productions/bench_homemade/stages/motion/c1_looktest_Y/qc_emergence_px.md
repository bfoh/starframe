# Letter emergence on screen (pixels)

Subject: `productions/bench_homemade/stages/motion/c1_looktest_Y/frames`  
Created: 2026-11-20T23:48:34  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LA-EMERGE-PX | 4 | >= 6 | FAIL | fastest on screen (box mean): G21 (largest one-frame step 0.59 of its range at f84); 10 letters measured |
| LA-EMERGE-PX-PEAK | 4 | >= 3 | PASS | fastest bright part (box p95): G21; practice value, half of LA-EMERGE-PX |
| LA-VISIBLE-GROWTH-PX | 0.017 | >= 0.15 | FAIL | G18: screen-height growth still to come when the letter is first half-seen ON SCREEN (f86); same threshold as letter_qc LA-VISIBLE-GROWTH |
| LA-ARRIVAL-FLASH | 0.64 | <= 0.25 | FAIL | G17: brightest arrival frame above its landed level, share of its rise (glints while turning) |

## Notes

- display = mean luma of the letter's own final screen box, 0 at the frame before its key, 1 five frames after full key. A neighbour or the emblem inside the box biases it; the box excludes other letters' boxes.
