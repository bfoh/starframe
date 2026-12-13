# Lighting QC (measured)

Subject: `frames/f0188.png`  
Created: 2026-11-20T18:05:32  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.0058 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.2539 | >= 0.35 | FAIL | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.3363 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 44 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.531 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=1727, clip_frac=0, highlight_frac=0.00579, form_range=0.2539, subject_luma=0.3834, surround_luma=0.04711, separation=0.3363, gold_hue_median=44, gold_sat_median=0.5306
