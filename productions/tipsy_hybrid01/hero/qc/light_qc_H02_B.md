# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_hybrid01/hero/renders/B_v1/B_0001.png`  
Created: 2026-11-22T17:40:50  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0034 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.2641 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.7719 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.0406 | >= 0.12 | FAIL | subject separates from its surround |

## Notes

- raw: subject_px=326199, clip_frac=0.003357, highlight_frac=0.2641, form_range=0.7719, subject_luma=0.3097, surround_luma=0.3504, separation=0.04062, gold_hue_median=37.14, gold_sat_median=0.2143
