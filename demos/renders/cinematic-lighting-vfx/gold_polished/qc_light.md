# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematic-lighting-vfx/gold_polished/frames/f0001.png`  
Created: 2026-11-20T18:45:54  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0092 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.124 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.7948 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.2621 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 45.4 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.484 | >= 0.3 | PASS | gold must stay saturated, not beige/white |
| GLOW-HALO | 0.0749 | <= 0.25 | PASS | glow beside the edge lifts the surround by < 1/4 of the edge step (no second outline) |
| EDGE-CONTRAST | 0.1648 | >= 0.1 | PASS | median local luma step across the subject's edge (survives 8-bit encoding) |
| SURROUND-CRUSH | 0 | <= 0.5 | PASS | dark studio, not black: the surround next to the edge keeps some level |

## Notes

- raw: subject_px=16564, clip_frac=0.009177, highlight_frac=0.124, form_range=0.7948, subject_luma=0.4051, surround_luma=0.143, separation=0.2621, gold_hue_median=45.43, gold_sat_median=0.4837, glow_halo=0.07488, halo_inside_luma=0.4051, halo_near_luma=0.1725, halo_far_luma=0.1537, edge_contrast=0.1648, edge_contrast_p25=0.05595, edge_grad=0.07278, surround_crush=0
