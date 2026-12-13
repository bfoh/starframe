# Final-frame silhouette vs authoritative logo

Subject: `productions/bench_homemade/stages/motion/c2_emblem_reveal_v1/final_mask_1600.png vs productions/bench_homemade/brand/ref_emblem_1600x900_trace.png`  
Created: 2026-11-20T19:09:01  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9914 | >= 0.98 | PASS | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0.331 | <= 0.5 | PASS | 95 % of the outline within 0.5 % of logo height (1.00 px) |
| SIL-PRECISION | 0.998 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9934 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.10, p95 1.00, max (Hausdorff) 1.00; logo height 302 px
