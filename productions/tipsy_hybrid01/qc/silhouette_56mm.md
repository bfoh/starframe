# Final-frame silhouette vs authoritative logo

Subject: `qc/lockup_identity_rgba_56mm.png vs ../tipsy_proof02/brand/candidates/C2_PRESTIGE_WIDE_REFINED/word_mask.png`  
Created: 2026-11-22T12:10:24  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9619 | >= 0.98 | FAIL | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0.946 | <= 0.5 | FAIL | 95 % of the outline within 0.5 % of logo height (2.83 px) |
| SIL-PRECISION | 0.9736 | >= 0.98 | FAIL | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9876 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- aspect mismatch: reference 3024x1020, render 1280x720
- bbox alignment needed: scale x1.1541 / y0.6889, offset (-46, 66) px
- boundary px: mean 1.03, p95 2.83, max (Hausdorff) 6.40; logo height 299 px
