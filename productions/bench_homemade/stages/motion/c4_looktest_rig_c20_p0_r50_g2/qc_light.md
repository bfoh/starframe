# Lighting QC (measured)

Subject: `productions/bench_homemade/stages/motion/c4_looktest_rig_c20_p0_r50_g2/frames/f0188.png`  
Created: 2026-11-20T19:40:51  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.2768 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.6082 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.5109 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 46.9 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.434 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=1727, clip_frac=0, highlight_frac=0.2768, form_range=0.6082, subject_luma=0.5297, surround_luma=0.01871, separation=0.5109, gold_hue_median=46.92, gold_sat_median=0.4335
