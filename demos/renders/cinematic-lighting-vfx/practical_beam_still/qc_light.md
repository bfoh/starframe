# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematic-lighting-vfx/practical_beam_still/frames/f0040.png`  
Created: 2026-11-20T18:55:11  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0039 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.1322 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.6165 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.2645 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 43.2 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.503 | >= 0.3 | PASS | gold must stay saturated, not beige/white |
| BEAM-CONTRAST | 0.1924 | >= 0.1 | PASS | a beam the audience must follow needs luminance contrast with what it crosses |
| GLOW-HALO | 0.1902 | <= 0.25 | PASS | glow beside the edge lifts the surround by < 1/4 of the edge step (no second outline) |
| EDGE-CONTRAST | 0.2492 | >= 0.1 | PASS | median local luma step across the subject's edge (survives 8-bit encoding) |
| LEGIBILITY | 0.9907 | >= 0.8 | PASS | display edge gradient kept vs the same frame without bloom (<= 1/5 spent on glow) |
| SURROUND-CRUSH | 0.001 | <= 0.5 | PASS | dark studio, not black: the surround next to the edge keeps some level |

## Notes

- raw: subject_px=3041, clip_frac=0.003946, highlight_frac=0.1322, form_range=0.6165, subject_luma=0.4429, surround_luma=0.1783, separation=0.2645, gold_hue_median=43.24, gold_sat_median=0.5031, beam_luma=0.2062, beam_surround_luma=0.01386, beam_contrast=0.1924, glow_halo=0.1902, halo_inside_luma=0.4429, halo_near_luma=0.174, halo_far_luma=0.1108, edge_contrast=0.2492, edge_contrast_p25=0.1522, edge_grad=0.08423, surround_crush=0.000961, ref_edge_grad=0.08502, legibility=0.9907, ref_glow_halo=0.1806, ref_edge_contrast=0.2494
