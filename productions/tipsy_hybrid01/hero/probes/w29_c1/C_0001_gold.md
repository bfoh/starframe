# Lighting QC (measured)

Subject: `probes/w29_c1/C_0001.png`  
Created: 2026-11-22T16:28:38  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.2402 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.7719 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.1328 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 38.5 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.317 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=9354, clip_frac=0, highlight_frac=0.2402, form_range=0.7719, subject_luma=0.4195, surround_luma=0.2868, separation=0.1328, gold_hue_median=38.49, gold_sat_median=0.3168
