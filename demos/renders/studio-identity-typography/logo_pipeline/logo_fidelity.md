# Logo trace fidelity (trace rasterised back vs source mask)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/test_logo.png`  
Created: 2026-11-20T18:50:39  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| TRACE-IOU | 0.9905 | >= 0.99 | PASS | the trace must reproduce its own source |
| TRACE-BOUNDARY-P95-PX | 1 | <= 1.0 | PASS | 95 % of the outline within 1 source pixel |

## Notes

- 11 glyph groups, 5 holes, 652 vertices; image 1600x900 (upscale 1)
