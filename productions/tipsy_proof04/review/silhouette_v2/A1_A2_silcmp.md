# Final-frame silhouette vs authoritative logo

Subject: `review/silhouette_v2/A1_A2_letters_rgba.png vs review/silhouette_v2/target_mask.png`  
Created: 2026-11-22T07:24:23  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9961 | >= 0.98 | PASS | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0 | <= 0.5 | PASS | 95 % of the outline within 0.5 % of logo height (0.00 px) |
| SIL-PRECISION | 0.9992 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9969 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.05, p95 0.00, max (Hausdorff) 2.00; logo height 144 px
