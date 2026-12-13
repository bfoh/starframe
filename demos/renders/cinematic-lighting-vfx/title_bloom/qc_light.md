# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematic-lighting-vfx/title_bloom/frames/f0001.png`  
Created: 2026-11-20T18:57:14  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0026 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.1504 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.7144 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.3701 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 46.1 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.471 | >= 0.3 | PASS | gold must stay saturated, not beige/white |
| GLOW-HALO | 0.0603 | <= 0.25 | PASS | glow beside the edge lifts the surround by < 1/4 of the edge step (no second outline) |
| EDGE-CONTRAST | 0.4261 | >= 0.1 | PASS | median local luma step across the subject's edge (survives 8-bit encoding) |
| LEGIBILITY | 0.9908 | >= 0.8 | PASS | display edge gradient kept vs the same frame without bloom (<= 1/5 spent on glow) |
| SURROUND-CRUSH | 0.086 | <= 0.5 | PASS | dark studio, not black: the surround next to the edge keeps some level |

## Notes

- raw: subject_px=6151, clip_frac=0.002601, highlight_frac=0.1504, form_range=0.7144, subject_luma=0.5225, surround_luma=0.1524, separation=0.3701, gold_hue_median=46.09, gold_sat_median=0.4713, glow_halo=0.06026, halo_inside_luma=0.5225, halo_near_luma=0.1645, halo_far_luma=0.1416, edge_contrast=0.4261, edge_contrast_p25=0.1772, edge_grad=0.1241, surround_crush=0.08596, ref_edge_grad=0.1253, legibility=0.9908, ref_glow_halo=0.04959, ref_edge_contrast=0.428
