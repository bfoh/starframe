# Final-frame silhouette vs authoritative logo

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/final_frame_plain/final_mask_50mm.png vs /Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/test_logo.png`  
Created: 2026-11-20T18:53:03  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.8657 | >= 0.98 | FAIL | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 2.121 | <= 0.5 | FAIL | 95 % of the outline within 0.5 % of logo height (3.61 px) |
| SIL-PRECISION | 0.8668 | >= 0.98 | FAIL | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9986 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.77, p95 3.61, max (Hausdorff) 5.66; logo height 170 px
