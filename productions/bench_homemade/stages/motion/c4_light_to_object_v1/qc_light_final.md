# Lighting QC (measured)

Subject: `productions/bench_homemade/stages/motion/c4_light_to_object_v1/frames/f0188.png`  
Created: 2026-11-20T18:53:49  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.6271 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.2907 | >= 0.35 | FAIL | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.6467 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 48.2 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.37 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=1727, clip_frac=0, highlight_frac=0.6271, form_range=0.2907, subject_luma=0.709, surround_luma=0.06232, separation=0.6467, gold_hue_median=48.2, gold_sat_median=0.37
