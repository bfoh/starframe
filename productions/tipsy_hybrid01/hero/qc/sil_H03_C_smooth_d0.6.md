# Final-frame silhouette vs authoritative logo

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_hybrid01/hero/qc/H03_C_smooth_identity_rgba.png vs /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_hybrid01/hero/qc/target_H03_C_v3_d0.6.png`  
Created: 2026-11-22T17:41:00  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9891 | >= 0.98 | PASS | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0.407 | <= 0.5 | PASS | 95 % of the outline within 0.5 % of logo height (1.00 px) |
| SIL-PRECISION | 0.9983 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9908 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.25, p95 1.00, max (Hausdorff) 3.61; logo height 246 px
