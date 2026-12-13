# Final-frame silhouette vs authoritative logo

Subject: `hero/qc/C_identity_rgba.png vs hero/qc/target_C_d0.0.png`  
Created: 2026-11-22T13:37:15  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9331 | >= 0.98 | FAIL | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 1.205 | <= 0.5 | FAIL | 95 % of the outline within 0.5 % of logo height (3.00 px) |
| SIL-PRECISION | 0.9757 | >= 0.98 | FAIL | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9553 | >= 0.98 | FAIL | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 1.54, p95 3.00, max (Hausdorff) 6.71; logo height 249 px
