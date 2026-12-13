# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematic-lighting-vfx/gold_point/frames/f0001.png`  
Created: 2026-11-20T18:14:52  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0017 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.0239 | in [0.03, 0.4] | FAIL | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.4612 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.2084 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 45 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.505 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=15513, clip_frac=0.001676, highlight_frac=0.02385, form_range=0.4612, subject_luma=0.2435, surround_luma=0.03514, separation=0.2084, gold_hue_median=45, gold_sat_median=0.5045
