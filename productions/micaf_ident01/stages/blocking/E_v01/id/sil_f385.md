# Final-frame silhouette vs authoritative logo

Subject: `lock_mask_f385.png vs ../../../../identity/ref/lockup_ref_1600.png`  
Created: 2026-12-04T16:01:19  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9426 | >= 0.98 | FAIL | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0.894 | <= 0.5 | FAIL | 95 % of the outline within 0.5 % of logo height (2.24 px) |
| SIL-PRECISION | 0.9554 | >= 0.98 | FAIL | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9859 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- aspect mismatch: reference 1600x900, render 960x400
- bbox alignment needed: scale x0.9731 / y1.3298, offset (4, -31) px
- boundary px: mean 0.88, p95 2.24, max (Hausdorff) 3.16; logo height 250 px
