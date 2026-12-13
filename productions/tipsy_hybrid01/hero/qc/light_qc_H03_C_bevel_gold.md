# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_hybrid01/hero/renders/H03_C_v3/C_0001.png`  
Created: 2026-11-22T17:40:57  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.2041 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.807 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.0786 | >= 0.12 | FAIL | subject separates from its surround |
| GOLD-HUE | 40 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.406 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=38046, clip_frac=0, highlight_frac=0.2041, form_range=0.807, subject_luma=0.3634, surround_luma=0.2849, separation=0.07856, gold_hue_median=40, gold_sat_median=0.406
