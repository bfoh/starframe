# Final-frame silhouette vs authoritative logo

Subject: `identity/masks/type_only.png vs identity/ref/type_ref_1600.png`  
Created: 2026-11-30T20:07:15  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9814 | >= 0.98 | PASS | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 1.02 | <= 0.5 | FAIL | 95 % of the outline within 0.5 % of logo height (1.00 px) |
| SIL-PRECISION | 0.9988 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9826 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.12, p95 1.00, max (Hausdorff) 1.00; logo height 98 px
