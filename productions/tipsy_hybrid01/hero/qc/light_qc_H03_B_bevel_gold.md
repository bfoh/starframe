# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_hybrid01/hero/renders/H03_B_v3/B_0001.png`  
Created: 2026-11-22T17:40:52  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.1064 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.8001 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.0146 | >= 0.12 | FAIL | subject separates from its surround |
| GOLD-HUE | 39.7 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.355 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=74879, clip_frac=0, highlight_frac=0.1064, form_range=0.8001, subject_luma=0.2292, surround_luma=0.2438, separation=0.01462, gold_hue_median=39.66, gold_sat_median=0.3554
