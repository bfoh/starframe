# Logo trace fidelity (trace rasterised back vs source mask)

Subject: `brand/candidates/C_PRESTIGE_WIDE/word_mask.png`  
Created: 2026-11-21T22:58:10  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| TRACE-IOU | 0.9992 | >= 0.99 | PASS | the trace must reproduce its own source |
| TRACE-BOUNDARY-P95-PX | 0 | <= 1.0 | PASS | 95 % of the outline within 1 source pixel |

## Notes

- 5 glyph groups, 1 holes, 351 vertices; image 3103x1020 (upscale 1)
