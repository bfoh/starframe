# Lighting QC (measured)

Subject: `MC_C_recognition_moment/renders/lookdev_v2/f0168.png`  
Created: 2026-11-22T10:54:50  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.9173 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.3045 | >= 0.35 | FAIL | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.4978 | >= 0.12 | PASS | subject separates from its surround |

## Notes

- raw: subject_px=33812, clip_frac=0, highlight_frac=0.9173, form_range=0.3045, subject_luma=0.8308, surround_luma=0.3329, separation=0.4978, gold_hue_median=37.5, gold_sat_median=0.03111
