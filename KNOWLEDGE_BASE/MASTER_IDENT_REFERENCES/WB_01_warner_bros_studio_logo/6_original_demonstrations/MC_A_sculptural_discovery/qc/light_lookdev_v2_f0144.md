# Lighting QC (measured)

Subject: `MC_A_sculptural_discovery/renders/lookdev_v2/f0144.png`  
Created: 2026-11-22T10:54:48  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0008 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.0824 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.6056 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.1182 | >= 0.12 | FAIL | subject separates from its surround |

## Notes

- raw: subject_px=122413, clip_frac=0.0008169, highlight_frac=0.08235, form_range=0.6056, subject_luma=0.1692, surround_luma=0.05104, separation=0.1182, gold_hue_median=30.63, gold_sat_median=0.6777
