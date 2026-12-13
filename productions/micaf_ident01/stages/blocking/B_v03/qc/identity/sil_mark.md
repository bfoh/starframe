# Final-frame silhouette vs authoritative logo

Subject: `stages/blocking/B_v03/qc/identity/b3_lock_mark.png vs identity/ref/mark_ref_1600.png`  
Created: 2026-12-04T05:24:56  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9924 | >= 0.98 | PASS | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0.511 | <= 0.5 | FAIL | 95 % of the outline within 0.5 % of logo height (1.41 px) |
| SIL-PRECISION | 0.9966 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9958 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- aspect mismatch: reference 1600x900, render 1600x667
- bbox alignment needed: scale x0.9677 / y1.3128, offset (8, -49) px
- boundary px: mean 0.39, p95 1.41, max (Hausdorff) 4.47; logo height 277 px
