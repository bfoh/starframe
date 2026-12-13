# Final-frame silhouette vs authoritative logo

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/final_frame_plain/final_mask_300mm.png vs /Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/test_logo.png`  
Created: 2026-11-20T18:52:28  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.9667 | >= 0.98 | FAIL | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0.588 | <= 0.5 | FAIL | 95 % of the outline within 0.5 % of logo height (1.00 px) |
| SIL-PRECISION | 0.9679 | >= 0.98 | FAIL | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9988 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.19, p95 1.00, max (Hausdorff) 1.00; logo height 170 px
