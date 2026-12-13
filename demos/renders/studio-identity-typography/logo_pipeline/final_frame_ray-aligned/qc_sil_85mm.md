# Final-frame silhouette vs authoritative logo

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/final_frame_ray-aligned/final_mask_85mm.png vs /Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/test_logo.png`  
Created: 2026-11-20T18:55:26  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9924 | >= 0.98 | PASS | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0 | <= 0.5 | PASS | 95 % of the outline within 0.5 % of logo height (0.00 px) |
| SIL-PRECISION | 0.9938 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9986 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.04, p95 0.00, max (Hausdorff) 1.00; logo height 170 px
