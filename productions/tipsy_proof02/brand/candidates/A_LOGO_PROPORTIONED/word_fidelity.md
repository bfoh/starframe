# Logo trace fidelity (trace rasterised back vs source mask)

Subject: `brand/candidates/A_LOGO_PROPORTIONED/word_mask.png`  
Created: 2026-11-21T22:57:46  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| TRACE-IOU | 0.9985 | >= 0.99 | PASS | the trace must reproduce its own source |
| TRACE-BOUNDARY-P95-PX | 1 | <= 1.0 | PASS | 95 % of the outline within 1 source pixel |

## Notes

- 5 glyph groups, 1 holes, 369 vertices; image 2903x1020 (upscale 1)
