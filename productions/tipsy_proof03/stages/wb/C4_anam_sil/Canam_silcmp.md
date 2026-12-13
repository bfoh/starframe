# Final-frame silhouette vs authoritative logo

Subject: `stages/wb/C4_anam_sil/Canam_letters_rgba.png vs stages/wb/C4_anam_sil/target_mask.png`  
Created: 2026-11-22T06:01:47  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9972 | >= 0.98 | PASS | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0 | <= 0.5 | PASS | 95 % of the outline within 0.5 % of logo height (0.00 px) |
| SIL-PRECISION | 0.9992 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9981 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.03, p95 0.00, max (Hausdorff) 2.00; logo height 144 px
