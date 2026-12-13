# Lighting QC (measured)

Subject: `renders/C_v2/C_0001.png`  
Created: 2026-11-22T13:30:28  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0312 | <= 0.02 | FAIL | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.6004 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.9212 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.5029 | >= 0.12 | PASS | subject separates from its surround |

## Notes

- raw: subject_px=145170, clip_frac=0.03123, highlight_frac=0.6004, form_range=0.9212, subject_luma=0.5741, surround_luma=0.07119, separation=0.5029, gold_hue_median=25.71, gold_sat_median=0.0641
