# Lighting QC (measured)

Subject: `productions/bench_homemade/stages/motion/c4_looktest_rig_r15/frames/f0188.png`  
Created: 2026-11-20T19:30:46  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.1285 | <= 0.02 | FAIL | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.5206 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.7254 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.4481 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 48 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.313 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=1727, clip_frac=0.1285, highlight_frac=0.5206, form_range=0.7254, subject_luma=0.6759, surround_luma=0.2278, separation=0.4481, gold_hue_median=48, gold_sat_median=0.3128
