# Final-frame silhouette vs authoritative logo

Subject: `qc/lockup_identity_rgba_f0120_v2.png vs ../tipsy_proof02/brand/candidates/C2_PRESTIGE_WIDE_REFINED/word_mask.png`  
Created: 2026-11-22T12:09:34  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9566 | >= 0.98 | FAIL | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 1.075 | <= 0.5 | FAIL | 95 % of the outline within 0.5 % of logo height (2.00 px) |
| SIL-PRECISION | 0.9654 | >= 0.98 | FAIL | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9905 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- aspect mismatch: reference 3024x1020, render 1280x720
- bbox alignment needed: scale x0.7205 / y0.4286, offset (188, 123) px
- boundary px: mean 0.74, p95 2.00, max (Hausdorff) 4.24; logo height 186 px
