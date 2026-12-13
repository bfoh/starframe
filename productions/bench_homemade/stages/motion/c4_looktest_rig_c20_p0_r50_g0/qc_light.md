# Lighting QC (measured)

Subject: `productions/bench_homemade/stages/motion/c4_looktest_rig_c20_p0_r50_g0/frames/f0188.png`  
Created: 2026-11-20T19:39:47  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.0035 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.1865 | >= 0.35 | FAIL | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.2223 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 43 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.593 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=1727, clip_frac=0, highlight_frac=0.003474, form_range=0.1865, subject_luma=0.2309, surround_luma=0.008562, separation=0.2223, gold_hue_median=43.02, gold_sat_median=0.5934
