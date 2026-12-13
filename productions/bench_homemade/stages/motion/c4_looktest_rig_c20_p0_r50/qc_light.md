# Lighting QC (measured)

Subject: `productions/bench_homemade/stages/motion/c4_looktest_rig_c20_p0_r50/frames/f0188.png`  
Created: 2026-11-20T19:37:12  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0006 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.6827 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.574 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.7198 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 49.4 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.271 | >= 0.3 | FAIL | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=1727, clip_frac=0.000579, highlight_frac=0.6827, form_range=0.574, subject_luma=0.7539, surround_luma=0.03401, separation=0.7198, gold_hue_median=49.35, gold_sat_median=0.2706
