# Final-frame silhouette vs authoritative logo

Subject: `productions/bench_homemade/stages/motion/c2_emblem_reveal_v1/final_mask.png vs productions/bench_homemade/brand/ref_emblem_960x540_trace.png`  
Created: 2026-11-20T18:58:06  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.981 | >= 0.98 | PASS | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0.549 | <= 0.5 | FAIL | 95 % of the outline within 0.5 % of logo height (1.00 px) |
| SIL-PRECISION | 0.998 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9829 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.13, p95 1.00, max (Hausdorff) 1.41; logo height 182 px
