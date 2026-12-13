# Word legibility proxy (fixed 3D letters, moving camera)

Subject: `id`  
Created: 2026-11-22T19:12:23  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LEG-EARLY-WORD | 0 | <= 0.2 | PASS | highest word score before f73 (at f1) |
| LEG-EARLY-PARTIAL | 0 | <= 1 | PASS | longest run of adjacent readable letters before f73 (at f1): a partial word |
| LEG-EARLY-MIRROR | 0 | <= 0.2 | PASS | mirrored word score before f73 (f1) |
| LEG-FIRST | 109 | in [68, 92] | FAIL | first frame of a run of >= 12 frames with word score >= 0.5 (sampled every 1; None = never) |
| LEG-LATE | 1 | >= 0.6 | PASS | lowest word score from f193 (at f193) |

## Notes

- PROXY, not a reading test: thresholds are practice values (21 Nov 2026) to be calibrated against the Director's and independent viewers' unlabelled 24 fps viewing. A letter cropped by the frame scores 0 even if a viewer could guess it; italic and bold shapes may read at steeper angles than the ramp assumes.
