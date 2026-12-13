# Final-frame silhouette vs authoritative logo

Subject: `productions/bench_homemade/stages/motion/c1_letter_arrival_v2/final_mask.png vs productions/bench_homemade/brand/ref_logo_960x540_brandbox.png`  
Created: 2026-11-20T19:20:30  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9768 | >= 0.98 | FAIL | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0.37 | <= 0.5 | PASS | 95 % of the outline within 0.5 % of logo height (1.00 px) |
| SIL-PRECISION | 0.9881 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9884 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.11, p95 1.00, max (Hausdorff) 1.41; logo height 270 px
