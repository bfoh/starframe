# Lighting QC (measured)

Subject: `productions/bench_homemade/stages/motion/c2_looktest_rig_rim60/frames/f0180.png`  
Created: 2026-11-20T19:51:15  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.1479 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.5267 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.3659 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 45 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.493 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=3083, clip_frac=0, highlight_frac=0.1479, form_range=0.5267, subject_luma=0.4609, surround_luma=0.09502, separation=0.3659, gold_hue_median=45, gold_sat_median=0.493
