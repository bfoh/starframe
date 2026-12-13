# Word legibility proxy (fixed 3D letters, moving camera)

Subject: `productions/tipsy_proof02/stages/path_v4/id/frames`  
Created: 2026-11-21T23:45:59  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LEG-EARLY-WORD | 0 | <= 0.2 | PASS | highest word score before f254 (at f144) |
| LEG-EARLY-PARTIAL | 3 | <= 1 | WARN | longest run of adjacent readable letters before f254 (at f250): a partial word |
| LEG-EARLY-MIRROR | 0 | <= 0.2 | PASS | mirrored word score before f254 (f144) |
| LEG-FIRST | 264 | in [256, 280] | PASS | first frame of a run of >= 12 frames with word score >= 0.5 (sampled every 2; None = never) |
| LEG-LATE | 1 | >= 0.6 | PASS | lowest word score from f280 (at f280) |

## Notes

- PROXY, not a reading test: thresholds are practice values (21 Nov 2026) to be calibrated against the Director's and independent viewers' unlabelled 24 fps viewing. A letter cropped by the frame scores 0 even if a viewer could guess it; italic and bold shapes may read at steeper angles than the ramp assumes.
