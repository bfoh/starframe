# Final-frame silhouette vs authoritative logo

Subject: `stages/blocking/B_v02/qc/identity/b2_lock_full.png vs identity/ref/lockup_ref_1600.png`  
Created: 2026-12-04T04:01:33  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9803 | >= 0.98 | PASS | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0.243 | <= 0.5 | PASS | 95 % of the outline within 0.5 % of logo height (1.00 px) |
| SIL-PRECISION | 0.9878 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9923 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- aspect mismatch: reference 1600x900, render 1600x667
- bbox alignment needed: scale x0.9654 / y1.3079, offset (8, -49) px
- boundary px: mean 0.51, p95 1.00, max (Hausdorff) 5.00; logo height 412 px
