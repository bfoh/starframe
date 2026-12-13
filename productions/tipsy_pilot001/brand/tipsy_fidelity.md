# Logo trace fidelity (trace rasterised back vs source mask)

Subject: `productions/tipsy_pilot001/brand/tipsy_crop.png`  
Created: 2026-11-21T20:05:22  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| TRACE-IOU | 0.9981 | >= 0.99 | PASS | the trace must reproduce its own source |
| TRACE-BOUNDARY-P95-PX | 0.25 | <= 1.0 | PASS | 95 % of the outline within 1 source pixel |

## Notes

- 5 glyph groups, 1 holes, 935 vertices; image 2448x680 (upscale 4)
