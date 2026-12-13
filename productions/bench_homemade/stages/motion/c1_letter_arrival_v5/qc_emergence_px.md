# Letter emergence on screen (pixels)

Subject: `productions/bench_homemade/stages/motion/c1_letter_arrival_v5/frames`  
Created: 2026-11-20T23:47:32  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LA-EMERGE-PX | 1 | >= 6 | FAIL | fastest on screen (box mean): G05 (largest one-frame step 1.01 of its range at f64); 19 letters measured |
| LA-EMERGE-PX-PEAK | 1 | >= 3 | WARN | fastest bright part (box p95): G03; practice value, half of LA-EMERGE-PX |
| LA-VISIBLE-GROWTH-PX | 0.242 | >= 0.15 | PASS | G25: screen-height growth still to come when the letter is first half-seen ON SCREEN (f46); same threshold as letter_qc LA-VISIBLE-GROWTH |
| LA-ARRIVAL-FLASH | 4.576 | <= 0.25 | FAIL | G19: brightest arrival frame above its landed level, share of its rise (glints while turning) |

## Notes

- display = mean luma of the letter's own final screen box, 0 at the frame before its key, 1 five frames after full key. A neighbour or the emblem inside the box biases it; the box excludes other letters' boxes.
