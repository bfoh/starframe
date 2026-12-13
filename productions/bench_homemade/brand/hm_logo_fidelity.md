# Logo trace fidelity (trace rasterised back vs source mask)

Subject: `/Users/ebenezerbarning/Desktop/homemade/HOME_MADE_HOUSE_OF_A_THOUSAND_STORIES_V3/01_BRAND/APPROVED_VISUAL_REFERENCE.png`  
Created: 2026-11-20T17:13:59  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| TRACE-IOU | 0.9906 | >= 0.99 | PASS | the trace must reproduce its own source |
| TRACE-BOUNDARY-P95-PX | 1 | <= 1.0 | PASS | 95 % of the outline within 1 source pixel |

## Notes

- 26 glyph groups, 9 holes, 1155 vertices; image 1774x887 (upscale 1)
