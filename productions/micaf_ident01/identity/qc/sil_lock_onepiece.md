# Final-frame silhouette vs authoritative logo

Subject: `identity/masks/lock_onepiece.png vs identity/ref/lockup_ref_1600.png`  
Created: 2026-11-30T20:07:08  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9926 | >= 0.98 | PASS | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0.235 | <= 0.5 | PASS | 95 % of the outline within 0.5 % of logo height (1.00 px) |
| SIL-PRECISION | 0.9997 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9929 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.20, p95 1.00, max (Hausdorff) 1.41; logo height 426 px
