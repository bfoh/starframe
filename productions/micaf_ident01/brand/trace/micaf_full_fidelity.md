# Logo trace fidelity (trace rasterised back vs source mask)

Subject: `productions/micaf_ident01/brand/received/MICAF_STUDIOS_logo_chat_attachment_2026-11-30.jpg`  
Created: 2026-11-30T19:19:52  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| TRACE-IOU | 0.9988 | >= 0.99 | PASS | the trace must reproduce its own source |
| TRACE-BOUNDARY-P95-PX | 0.5 | <= 1.0 | PASS | 95 % of the outline within 1 source pixel |

## Notes

- 13 glyph groups, 3 holes, 1409 vertices; image 1412x1110 (upscale 2)
