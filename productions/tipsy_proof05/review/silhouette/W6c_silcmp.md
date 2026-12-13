# Final-frame silhouette vs authoritative logo

Subject: `../tipsy_proof05/review/silhouette/W6c_letters_rgba.png vs ../tipsy_proof05/review/silhouette/target_mask.png`  
Created: 2026-11-22T09:21:28  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9986 | >= 0.98 | PASS | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0 | <= 0.5 | PASS | 95 % of the outline within 0.5 % of logo height (0.00 px) |
| SIL-PRECISION | 0.9999 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9987 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.06, p95 0.00, max (Hausdorff) 122.02; logo height 144 px
