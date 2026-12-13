# Word legibility proxy (fixed 3D letters, moving camera)

Subject: `productions/tipsy_pilot001/stages/blocking/v2_id/frames`  
Created: 2026-11-21T20:22:55  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LEG-EARLY-WORD | 0.659 | <= 0.2 | FAIL | highest word score before f240 (at f239) |
| LEG-EARLY-PARTIAL | 5 | <= 1 | WARN | longest run of adjacent readable letters before f240 (at f232): a partial word |
| LEG-EARLY-MIRROR | 0 | <= 0.2 | PASS | mirrored word score before f240 (f144) |
| LEG-FIRST | 232 | in [252, 276] | FAIL | first frame of a run of >= 12 frames with word score >= 0.5 (sampled every 4; None = never) |
| LEG-LATE | 1 | >= 0.6 | PASS | lowest word score from f288 (at f288) |

## Notes

- PROXY, not a reading test: thresholds are practice values (21 Nov 2026) to be calibrated against the Director's and independent viewers' unlabelled 24 fps viewing. A letter cropped by the frame scores 0 even if a viewer could guess it; italic and bold shapes may read at steeper angles than the ramp assumes.
