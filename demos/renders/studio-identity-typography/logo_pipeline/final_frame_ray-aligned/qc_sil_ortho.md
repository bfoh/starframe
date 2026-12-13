# Final-frame silhouette vs authoritative logo

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/final_frame_ray-aligned/final_mask_ortho.png vs /Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/test_logo.png`  
Created: 2026-11-20T18:54:46  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9008 | >= 0.98 | FAIL | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 1.315 | <= 0.5 | FAIL | 95 % of the outline within 0.5 % of logo height (2.24 px) |
| SIL-PRECISION | 0.9012 | >= 0.98 | FAIL | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9995 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.55, p95 2.24, max (Hausdorff) 3.00; logo height 170 px
