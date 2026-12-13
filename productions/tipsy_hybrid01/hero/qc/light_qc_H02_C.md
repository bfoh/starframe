# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_hybrid01/hero/renders/C_v3/C_0001.png`  
Created: 2026-11-22T17:40:53  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0182 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.5723 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.9081 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.4836 | >= 0.12 | PASS | subject separates from its surround |

## Notes

- raw: subject_px=145170, clip_frac=0.01815, highlight_frac=0.5723, form_range=0.9081, subject_luma=0.5495, surround_luma=0.06594, separation=0.4836, gold_hue_median=40, gold_sat_median=0.01786
