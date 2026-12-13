# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematic-lighting-vfx/projector_beam/frames/f0001.png`  
Created: 2026-11-20T18:17:32  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-SEPARATION | 0.3926 | >= 0.12 | PASS | subject separates from its surround |
| BEAM-CONTRAST | 0.1092 | >= 0.1 | PASS | a beam the audience must follow needs luminance contrast with what it crosses |

## Notes

- raw: subject_px=5237, clip_frac=0, highlight_frac=0, form_range=0.5428, subject_luma=0.4216, surround_luma=0.02903, separation=0.3926, gold_hue_median=41.38, gold_sat_median=0.1687, beam_luma=0.1193, beam_surround_luma=0.01011, beam_contrast=0.1092
