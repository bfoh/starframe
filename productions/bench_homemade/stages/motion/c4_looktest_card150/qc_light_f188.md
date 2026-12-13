# Lighting QC (measured)

Subject: `productions/bench_homemade/stages/motion/c4_looktest_card150/frames/f0188.png`  
Created: 2026-11-20T18:13:33  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.9427 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.239 | >= 0.35 | FAIL | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.7543 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 49.5 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.248 | >= 0.3 | FAIL | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=1727, clip_frac=0, highlight_frac=0.9427, form_range=0.239, subject_luma=0.8285, surround_luma=0.0742, separation=0.7543, gold_hue_median=49.5, gold_sat_median=0.2478
