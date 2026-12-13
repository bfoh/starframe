# Final-frame silhouette vs authoritative logo

Subject: `productions/tipsy_pilot001/stages/lookdev/geometry_inspection/views/sil_front/f0001.png vs productions/tipsy_pilot001/brand/tipsy_crop.png`  
Created: 2026-11-21T20:55:05  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9895 | >= 0.98 | PASS | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0.485 | <= 0.5 | PASS | 95 % of the outline within 0.5 % of logo height (1.00 px) |
| SIL-PRECISION | 0.9949 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9946 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- aspect mismatch: reference 612x170, render 960x540
- bbox alignment needed: scale x0.9274 / y0.4578, offset (28, 119) px
- boundary px: mean 0.19, p95 1.00, max (Hausdorff) 1.41; logo height 206 px
