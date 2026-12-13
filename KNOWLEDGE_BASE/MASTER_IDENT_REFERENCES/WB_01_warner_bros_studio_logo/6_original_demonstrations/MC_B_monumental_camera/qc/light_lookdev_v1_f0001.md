# Lighting QC (measured)

Subject: `MC_B_monumental_camera/renders/lookdev_v1/f0001.png`  
Created: 2026-11-22T10:54:48  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.0218 | >= 0.35 | FAIL | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.2802 | >= 0.12 | PASS | subject separates from its surround |

## Notes

- raw: subject_px=86727, clip_frac=0, highlight_frac=0, form_range=0.02183, subject_luma=0.1377, surround_luma=0.4179, separation=0.2802, gold_hue_median=217.5, gold_sat_median=0.1531
