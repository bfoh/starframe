# Lighting QC (measured)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematic-lighting-vfx/gold_studio/frames/f0001.png`  
Created: 2026-11-20T18:13:52  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0.0146 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.3416 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.6284 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.5838 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 46.5 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.414 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=15513, clip_frac=0.01463, highlight_frac=0.3416, form_range=0.6284, subject_luma=0.6215, surround_luma=0.03767, separation=0.5838, gold_hue_median=46.53, gold_sat_median=0.4138
