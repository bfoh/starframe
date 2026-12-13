# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematic-lighting-vfx/practical_beam/frames/f0040.png`  
Created: 2026-11-20T18:54:54  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.0007 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.4275 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.1855 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 42.5 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.459 | >= 0.3 | PASS | gold must stay saturated, not beige/white |
| BEAM-CONTRAST | 0.158 | >= 0.1 | PASS | a beam the audience must follow needs luminance contrast with what it crosses |
| GLOW-HALO | 0.2635 | <= 0.25 | FAIL | glow beside the edge lifts the surround by < 1/4 of the edge step (no second outline) |
| EDGE-CONTRAST | 0.2077 | >= 0.1 | PASS | median local luma step across the subject's edge (survives 8-bit encoding) |
| LEGIBILITY | 1 | >= 0.8 | PASS | display edge gradient kept vs the same frame without bloom (<= 1/5 spent on glow) |
| SURROUND-CRUSH | 0.1564 | <= 0.5 | PASS | dark studio, not black: the surround next to the edge keeps some level |

## Notes

- raw: subject_px=1351, clip_frac=0, highlight_frac=0.0007402, form_range=0.4275, subject_luma=0.3552, surround_luma=0.1698, separation=0.1855, gold_hue_median=42.5, gold_sat_median=0.4595, beam_luma=0.1722, beam_surround_luma=0.01419, beam_contrast=0.158, glow_halo=0.2635, halo_inside_luma=0.3552, halo_near_luma=0.1617, halo_far_luma=0.09243, edge_contrast=0.2077, edge_contrast_p25=0.1051, edge_grad=0.06225, surround_crush=0.1564, ref_edge_grad=0.06225, legibility=1, ref_glow_halo=0.2635, ref_edge_contrast=0.2077
