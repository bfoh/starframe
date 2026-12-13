# Lighting QC (measured)

Subject: `MC_B_monumental_camera/renders/lookdev_v1/f0192.png`  
Created: 2026-11-22T10:54:49  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.2923 | >= 0.35 | FAIL | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.3255 | >= 0.12 | PASS | subject separates from its surround |

## Notes

- raw: subject_px=145578, clip_frac=0, highlight_frac=0, form_range=0.2923, subject_luma=0.1607, surround_luma=0.4861, separation=0.3255, gold_hue_median=32, gold_sat_median=0.2458
