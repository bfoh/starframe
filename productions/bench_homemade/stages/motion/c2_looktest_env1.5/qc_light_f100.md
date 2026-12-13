# Lighting QC (measured)

Subject: `productions/bench_homemade/stages/motion/c2_looktest_env1.5/frames/f0100.png`  
Created: 2026-11-20T22:16:55  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.7451 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.8457 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.6186 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 49.2 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.27 | >= 0.3 | FAIL | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=3083, clip_frac=0, highlight_frac=0.7451, form_range=0.8457, subject_luma=0.6634, surround_luma=0.04478, separation=0.6186, gold_hue_median=49.18, gold_sat_median=0.2699
