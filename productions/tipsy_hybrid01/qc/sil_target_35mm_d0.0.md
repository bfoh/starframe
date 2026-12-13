# Final-frame silhouette vs authoritative logo

Subject: `qc/lockup_identity_rgba_f0120_v2.png vs qc/target_35mm_d0.0.png`  
Created: 2026-11-22T12:11:48  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.967 | >= 0.98 | FAIL | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0.744 | <= 0.5 | FAIL | 95 % of the outline within 0.5 % of logo height (1.41 px) |
| SIL-PRECISION | 0.9856 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9809 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.59, p95 1.41, max (Hausdorff) 4.12; logo height 190 px
