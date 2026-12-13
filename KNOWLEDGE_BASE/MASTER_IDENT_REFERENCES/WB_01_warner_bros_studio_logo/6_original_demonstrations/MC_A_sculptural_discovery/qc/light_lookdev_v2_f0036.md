# Lighting QC (measured)

Subject: `MC_A_sculptural_discovery/renders/lookdev_v2/f0036.png`  
Created: 2026-11-22T10:54:46  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0001 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.0114 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.261 | >= 0.35 | FAIL | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.0829 | >= 0.12 | FAIL | subject separates from its surround |

## Notes

- raw: subject_px=477035, clip_frac=9.224e-05, highlight_frac=0.01145, form_range=0.261, subject_luma=0.08719, surround_luma=0.004287, separation=0.0829, gold_hue_median=27.27, gold_sat_median=0.6574
