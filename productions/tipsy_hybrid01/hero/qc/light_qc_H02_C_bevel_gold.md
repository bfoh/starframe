# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_hybrid01/hero/renders/C_v3/C_0001.png`  
Created: 2026-11-22T17:40:54  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0695 | <= 0.02 | FAIL | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.279 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.9393 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.2065 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 37.8 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.428 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=37925, clip_frac=0.06948, highlight_frac=0.279, form_range=0.9393, subject_luma=0.4022, surround_luma=0.1957, separation=0.2065, gold_hue_median=37.81, gold_sat_median=0.428
