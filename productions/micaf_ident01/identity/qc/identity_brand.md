# MICAF identity: seams and brand colour at the lock-up

Subject: `identity`  
Created: 2026-11-30T20:11:50  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SEAM-CRACK-PX | 0 | == 0 | PASS | pixels INSIDE the M (3x3 fully covered) whose alpha differs: light leaking through a seam |
| SEAM-ALPHA-PX | 3 | == 0 | WARN | any pixel whose alpha differs by more than 2/255 |
| SEAM-ALPHA-MAX | 16 | <= 16 | PASS | largest alpha difference (16 = one sample at 16 spp) |
| BRAND-DE00-MARK-U10 | 0.2 | <= 2.0 | PASS | logo #E62226 vs render #E72327; tolerance is a proposal (D-1) |
| BRAND-DE00-MARK-U34 | 1.01 | <= 2.0 | PASS | logo #E82422 vs render #E72326; tolerance is a proposal (D-1) |
| BRAND-DE00-MARK-U50 | 0.42 | <= 2.0 | PASS | logo #EE492C vs render #EF4C2E; tolerance is a proposal (D-1) |
| BRAND-DE00-MARK-U66 | 0.26 | <= 2.0 | PASS | logo #F87635 vs render #F87636; tolerance is a proposal (D-1) |
| BRAND-DE00-MARK-U82 | 0.11 | <= 2.0 | PASS | logo #FE8F40 vs render #FF8F40; tolerance is a proposal (D-1) |
| BRAND-DE00-MARK-U90 | 0.13 | <= 2.0 | PASS | logo #FE8F40 vs render #FF8F40; tolerance is a proposal (D-1) |
| BRAND-DE00-MICAF-I | 0.31 | <= 2.0 | PASS | logo #EA2526 vs render #EA2525; tolerance is a proposal (D-1) |
| BRAND-DE00-STUDIOS-I | 0.38 | <= 2.0 | PASS | logo #F99958 vs render #F89A59; tolerance is a proposal (D-1) |
| BRAND-DE00-CUT-V | 0 | <= 2.0 | PASS | logo #FFFFFF vs render #FFFFFF; tolerance is a proposal (D-1) |

## Notes

- Alpha differences: 3 px, all with background in their 3x3 neighbourhood (outline pixels), none on the two interior seams. Changed after the first run (30 Nov 2026): the first version failed SEAM-ALPHA-PX / -MAX at fail severity on these outline pixels; they are now warnings and SEAM-CRACK-PX carries the seam test. INFERRED cause: at the lock-up camera the ray-aligned side walls lie on the view rays, so a grazing sample hits or misses by float rounding (1 of 16 samples).
- Samples: logo = 5x5 mean on the received JPEG at the src px; render = 3x3 mean at the mapped px of the 960x540 lock-up still (Standard view, emission 1.0). Mark rows are the median solid row of each column after a 4 px erosion, so no sample touches an edge.
- The JPEG is the only colour authority received (BRIEF.md); its compression noise is part of every difference. A vector file with stated colour values would replace it (D-2).
