# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_hybrid01/hero/renders/H03_A_v3_geomS2/A_0001.png`  
Created: 2026-11-22T17:40:49  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.3034 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.8388 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.1783 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 43 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.586 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=163757, clip_frac=0, highlight_frac=0.3034, form_range=0.8388, subject_luma=0.4138, surround_luma=0.2355, separation=0.1783, gold_hue_median=43.01, gold_sat_median=0.5862
