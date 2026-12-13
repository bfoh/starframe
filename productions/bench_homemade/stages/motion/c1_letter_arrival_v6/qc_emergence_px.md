# Letter emergence on screen (pixels)

Subject: `productions/bench_homemade/stages/motion/c1_letter_arrival_v6/frames`  
Created: 2026-11-21T00:09:30  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LA-EMERGE-PX | 4 | >= 6 | FAIL | fastest on screen (box mean): G21 (largest one-frame step 0.59 of its range at f84); 19 letters measured |
| LA-EMERGE-PX-PEAK | 3 | >= 6 | WARN | fastest bright part (box p95): G02. Two critics saw HOME MADE letters at 3-4 frames here as 'snapping to full size and white' (c1 v5, v6); practice value |
| LA-VISIBLE-GROWTH-PX | 0.017 | >= 0.15 | FAIL | G18: screen-height growth still to come when the letter is first half-seen ON SCREEN (f86); same threshold as letter_qc LA-VISIBLE-GROWTH |
| LA-ARRIVAL-FLASH | 0.64 | <= 0.25 | FAIL | G17: brightest arrival frame above its landed level, share of its rise (glints while turning) |

## Notes

- Small letters (a few px at 480x270) are measured on a sliver once neighbours' boxes are removed; motion blur and the rules can leak in (c1 look tests: the thin I read 0.02 growth in both variants). Read single small-letter values with care; trust the pattern across letters.
- display = mean luma of the letter's own final screen box, 0 at the frame before its key, 1 five frames after full key. A neighbour or the emblem inside the box biases it; the box excludes other letters' boxes.
