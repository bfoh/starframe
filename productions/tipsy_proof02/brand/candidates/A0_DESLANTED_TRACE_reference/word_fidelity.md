# Logo trace fidelity (trace rasterised back vs source mask)

Subject: `brand/candidates/A0_DESLANTED_TRACE_reference/word_mask.png`  
Created: 2026-11-21T22:57:34  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| TRACE-IOU | 0.9986 | >= 0.99 | PASS | the trace must reproduce its own source |
| TRACE-BOUNDARY-P95-PX | 1 | <= 1.0 | PASS | 95 % of the outline within 1 source pixel |

## Notes

- 5 glyph groups, 1 holes, 376 vertices; image 2921x1020 (upscale 1)
