# Final-frame silhouette vs authoritative logo

Subject: `qc/lockup_identity_rgba_56mm.png vs qc/target_56mm_d0.0.png`  
Created: 2026-11-22T12:11:50  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9605 | >= 0.98 | FAIL | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0.993 | <= 0.5 | FAIL | 95 % of the outline within 0.5 % of logo height (3.00 px) |
| SIL-PRECISION | 0.9855 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9742 | >= 0.98 | FAIL | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 1.10, p95 3.00, max (Hausdorff) 6.32; logo height 302 px
