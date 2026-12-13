# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_hybrid01/hero/renders/H03_C_v3/C_0001.png`  
Created: 2026-11-22T17:40:57  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.4858 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.7803 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.3318 | >= 0.12 | PASS | subject separates from its surround |

## Notes

- raw: subject_px=142464, clip_frac=0, highlight_frac=0.4858, form_range=0.7803, subject_luma=0.5248, surround_luma=0.193, separation=0.3318, gold_hue_median=40, gold_sat_median=0.05556
