# Final-frame silhouette vs authoritative logo

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/final_frame_ray-aligned/final_mask_300mm.png vs /Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/test_logo.png`  
Created: 2026-11-20T18:54:57  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9257 | >= 0.98 | FAIL | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 1.176 | <= 0.5 | FAIL | 95 % of the outline within 0.5 % of logo height (2.00 px) |
| SIL-PRECISION | 0.926 | >= 0.98 | FAIL | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9996 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.41, p95 2.00, max (Hausdorff) 2.24; logo height 170 px
