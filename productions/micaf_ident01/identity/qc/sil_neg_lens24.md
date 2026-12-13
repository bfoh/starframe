# Final-frame silhouette vs authoritative logo

Subject: `identity/masks/neg_lens24.png vs identity/ref/lockup_ref_1600.png`  
Created: 2026-11-30T20:07:17  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9739 | >= 0.98 | FAIL | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0.664 | <= 0.5 | FAIL | 95 % of the outline within 0.5 % of logo height (2.83 px) |
| SIL-PRECISION | 0.9792 | >= 0.98 | FAIL | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9944 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.70, p95 2.83, max (Hausdorff) 5.83; logo height 426 px
