# Final-frame silhouette vs authoritative logo

Subject: `identity/masks/type_zoom2.png vs identity/ref/type_ref_zoom2.png`  
Created: 2026-11-30T20:08:48  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9894 | >= 0.98 | PASS | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0.51 | <= 0.5 | FAIL | 95 % of the outline within 0.5 % of logo height (1.00 px) |
| SIL-PRECISION | 0.9993 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.99 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.14, p95 1.00, max (Hausdorff) 1.00; logo height 196 px
