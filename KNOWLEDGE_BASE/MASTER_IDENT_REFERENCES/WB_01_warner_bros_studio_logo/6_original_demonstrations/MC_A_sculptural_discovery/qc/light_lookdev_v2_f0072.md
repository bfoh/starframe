# Lighting QC (measured)

Subject: `MC_A_sculptural_discovery/renders/lookdev_v2/f0072.png`  
Created: 2026-11-22T10:54:47  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0002 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.0345 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.4755 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.1067 | >= 0.12 | FAIL | subject separates from its surround |

## Notes

- raw: subject_px=321285, clip_frac=0.0001992, highlight_frac=0.03452, form_range=0.4755, subject_luma=0.1327, surround_luma=0.02598, separation=0.1067, gold_hue_median=27.95, gold_sat_median=0.7587
