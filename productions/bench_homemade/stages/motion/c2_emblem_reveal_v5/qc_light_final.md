# Lighting QC (measured)

Subject: `productions/bench_homemade/stages/motion/c2_emblem_reveal_v5/frames/f0180.png`  
Created: 2026-11-20T23:00:28  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| LIGHT-CLIP | 0 | <= 0.02 | PASS | clipped highlights lose the subject's colour |
| LIGHT-HIGHLIGHTS | 0.1512 | in [0.03, 0.4] | PASS | metal needs some highlights to read as metal, not so many it reads blown |
| LIGHT-FORM-RANGE | 0.5407 | >= 0.35 | PASS | tonal range across the subject models its form |
| LIGHT-SEPARATION | 0.4503 | >= 0.12 | PASS | subject separates from its surround |
| GOLD-HUE | 45.4 | in [25, 60] | PASS | gold hue window (deg) |
| GOLD-SAT | 0.493 | >= 0.3 | PASS | gold must stay saturated, not beige/white |

## Notes

- raw: subject_px=3083, clip_frac=0, highlight_frac=0.1512, form_range=0.5407, subject_luma=0.4595, surround_luma=0.009207, separation=0.4503, gold_hue_median=45.43, gold_sat_median=0.493
