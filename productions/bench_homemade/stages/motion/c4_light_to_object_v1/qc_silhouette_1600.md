# Final-frame silhouette vs authoritative logo

Subject: `/private/tmp/claude-501/-Users-ebenezerbarning-Desktop-STARFRAME/89dff3f8-eaf7-47d1-b32e-0a08cd450a06/scratchpad/reel_mask_1600.png vs /private/tmp/claude-501/-Users-ebenezerbarning-Desktop-STARFRAME/89dff3f8-eaf7-47d1-b32e-0a08cd450a06/scratchpad/ref_reel_1600.png`  
Created: 2026-11-20T18:56:54  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SIL-IOU | 0.99 | >= 0.98 | PASS | final frame must reproduce the approved silhouette |
| SIL-BOUNDARY-P95 | 0.513 | <= 0.5 | FAIL | 95 % of the outline within 0.5 % of logo height (1.00 px) |
| SIL-PRECISION | 0.9979 | >= 0.98 | PASS | extra pixels: visible extrusion sides, glow, bloom |
| SIL-RECALL | 0.9921 | >= 0.98 | PASS | missing pixels: bevel rounding, occlusion, wrong pose |

## Notes

- boundary px: mean 0.10, p95 1.00, max (Hausdorff) 1.00; logo height 195 px
