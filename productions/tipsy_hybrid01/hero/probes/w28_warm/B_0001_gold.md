# Lighting QC (measured)

Subject: `probes/w28_warm/B_0001.png`  
Created: 2026-11-22T16:26:43  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.1134 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.7969 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.0016 | >= 0.12 | FAIL | subject separates from its surround |
| GOLD-HUE | 39.1 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.206 | >= 0.3 | FAIL | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=18696, clip_frac=0, highlight_frac=0.1134, form_range=0.7969, subject_luma=0.2464, surround_luma=0.2448, separation=0.001631, gold_hue_median=39.09, gold_sat_median=0.2057
