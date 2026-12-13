# Lighting QC (measured)

Subject: `renders/A_v1/A_0001.png`  
Created: 2026-11-22T13:35:21  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0307 | <= 0.02 | FAIL | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.3649 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.9591 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.4031 | >= 0.12 | PASS | subject separates from its surround |

## Notes

- raw: subject_px=802494, clip_frac=0.03069, highlight_frac=0.3649, form_range=0.9591, subject_luma=0.4116, surround_luma=0.008558, separation=0.4031, gold_hue_median=40, gold_sat_median=0.01266
