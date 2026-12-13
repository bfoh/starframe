# Lighting QC (measured)

Subject: `productions/bench_homemade/stages/motion/c2_looktest_env0.5/frames/f0100.png`  
Created: 2026-11-20T22:16:53  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.0029 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.6543 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.4652 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 46.6 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.44 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=3083, clip_frac=0, highlight_frac=0.002919, form_range=0.6543, subject_luma=0.4973, surround_luma=0.03203, separation=0.4652, gold_hue_median=46.59, gold_sat_median=0.4396
