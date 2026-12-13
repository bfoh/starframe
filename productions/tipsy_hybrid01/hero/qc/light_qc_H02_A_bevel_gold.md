# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_hybrid01/hero/renders/A_v2/A_0001.png`  
Created: 2026-11-22T17:40:45  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0714 | <= 0.02 | FAIL | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.1944 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.9603 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.0036 | >= 0.12 | FAIL | subject separates from its surround |
| GOLD-HUE | 39.4 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.671 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=315454, clip_frac=0.07138, highlight_frac=0.1944, form_range=0.9603, subject_luma=0.3445, surround_luma=0.3481, separation=0.003575, gold_hue_median=39.41, gold_sat_median=0.6711
