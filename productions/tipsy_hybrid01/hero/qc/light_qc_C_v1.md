# Lighting QC (measured)

Subject: `renders/C_v1/C_0001.png`  
Created: 2026-11-22T13:26:38  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0348 | <= 0.02 | FAIL | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.6116 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.9282 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.514 | >= 0.12 | PASS | subject separates from its surround |

## Notes

- raw: subject_px=145170, clip_frac=0.0348, highlight_frac=0.6116, form_range=0.9282, subject_luma=0.5936, surround_luma=0.0796, separation=0.514, gold_hue_median=26.67, gold_sat_median=0.05858
