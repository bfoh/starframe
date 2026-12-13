# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_hybrid01/hero/renders/B_v1/B_0001.png`  
Created: 2026-11-22T17:40:50  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.02 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.1437 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.7538 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.0101 | >= 0.12 | FAIL | subject separates from its surround |
| GOLD-HUE | 29.6 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.653 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=54020, clip_frac=0.01996, highlight_frac=0.1437, form_range=0.7538, subject_luma=0.3552, surround_luma=0.3653, separation=0.01008, gold_hue_median=29.62, gold_sat_median=0.6529
