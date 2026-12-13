# Word legibility proxy (fixed 3D letters, moving camera)

Subject: `id`  
Created: 2026-11-22T18:22:25  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LEG-EARLY-WORD | 1 | <= 0.2 | FAIL | highest word score before f120 (at f106) |
| LEG-EARLY-PARTIAL | 5 | <= 1 | WARN | longest run of adjacent readable letters before f120 (at f104): a partial word |
| LEG-EARLY-MIRROR | 0 | <= 0.2 | PASS | mirrored word score before f120 (f1) |
| LEG-FIRST | 104 | in [108, 132] | FAIL | first frame of a run of >= 12 frames with word score >= 0.5 (sampled every 1; None = never) |
| LEG-LATE | 1 | >= 0.6 | PASS | lowest word score from f133 (at f133) |

## Notes

- PROXY, not a reading test: thresholds are practice values (21 Nov 2026) to be calibrated against the Director's and independent viewers' unlabelled 24 fps viewing. A letter cropped by the frame scores 0 even if a viewer could guess it; italic and bold shapes may read at steeper angles than the ramp assumes.
