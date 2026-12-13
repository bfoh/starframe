# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematic-lighting-vfx/title_bloom/halo/f0001.png`  
Created: 2026-11-20T18:57:28  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0047 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.232 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.668 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.385 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 46.3 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.513 | >= 0.3 | PASS | gold must stay saturated, not beige/white |
| GLOW-HALO | 0.2212 | <= 0.25 | PASS | glow beside the edge lifts the surround by < 1/4 of the edge step (no second outline) |
| EDGE-CONTRAST | 0.3556 | >= 0.1 | PASS | median local luma step across the subject's edge (survives 8-bit encoding) |
| LEGIBILITY | 0.8457 | >= 0.8 | PASS | display edge gradient kept vs the same frame without bloom (<= 1/5 spent on glow) |
| SURROUND-CRUSH | 0 | <= 0.5 | PASS | dark studio, not black: the surround next to the edge keeps some level |

## Notes

- raw: subject_px=6151, clip_frac=0.004715, highlight_frac=0.232, form_range=0.668, subject_luma=0.5789, surround_luma=0.1939, separation=0.385, gold_hue_median=46.29, gold_sat_median=0.5134, glow_halo=0.2212, halo_inside_luma=0.5789, halo_near_luma=0.2676, halo_far_luma=0.1792, edge_contrast=0.3556, edge_contrast_p25=0.1637, edge_grad=0.106, surround_crush=0, ref_edge_grad=0.1253, legibility=0.8457, ref_glow_halo=0.04959, ref_edge_contrast=0.428
