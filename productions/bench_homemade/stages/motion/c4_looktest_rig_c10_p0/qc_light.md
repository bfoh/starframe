# Lighting QC (measured)

Subject: `productions/bench_homemade/stages/motion/c4_looktest_rig_c10_p0/frames/f0188.png`  
Created: 2026-11-20T19:34:39  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0023 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.6908 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.5927 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.7173 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 49.2 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.27 | >= 0.3 | FAIL | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=1727, clip_frac=0.002316, highlight_frac=0.6908, form_range=0.5927, subject_luma=0.7533, surround_luma=0.03604, separation=0.7173, gold_hue_median=49.23, gold_sat_median=0.2704
