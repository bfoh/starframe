# Lighting QC (measured)

Subject: `MC_C_recognition_moment/renders/lookdev_v2/f0040.png`  
Created: 2026-11-22T10:54:49  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.408 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.726 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.4581 | >= 0.12 | PASS | subject separates from its surround |

## Notes

- raw: subject_px=56364, clip_frac=0, highlight_frac=0.408, form_range=0.726, subject_luma=0.6456, surround_luma=0.1875, separation=0.4581, gold_hue_median=37.5, gold_sat_median=0.05102
