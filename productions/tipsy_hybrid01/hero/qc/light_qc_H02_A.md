# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_hybrid01/hero/renders/A_v2/A_0001.png`  
Created: 2026-11-22T17:40:45  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0281 | <= 0.02 | FAIL | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.3537 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.9515 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.3899 | >= 0.12 | PASS | subject separates from its surround |

## Notes

- raw: subject_px=802494, clip_frac=0.02809, highlight_frac=0.3537, form_range=0.9515, subject_luma=0.3972, surround_luma=0.007372, separation=0.3899, gold_hue_median=40, gold_sat_median=0.01709
