---
title: A pale champagne bevel in a blue world reads as pewter; fixing clipping can silently drain the gold
date: 2026-11-22
discipline: lighting-vfx
cause_status: suspected
production: tipsy_hybrid01
---
**Symptom:** H03 v2: bevel clipping fixed (7 % -> 0 %) but GOLD-SAT fell to 0.21-0.29 (< 0.30; H02 0.43-0.67); at 2x the C bevel read as brushed pewter, not champagne-gold

**Cause (suspected):** the champagne base (0.886, 0.757, 0.522) mirrors the blue haze and dark floor once the warm rims were removed; blue through a pale base comes out grey. Probe test (C, same world): a warm top card raised GOLD-SAT 0.211 -> 0.233 only; a warmer base raised it to 0.317 (0.92, 0.74, 0.42) and 0.380 (0.93, 0.71, 0.34)

**Fix:** world v3: champ 0.925, 0.73, 0.38 plus a warm champagne top card; GOLD-SAT re-measured on the finals

**Check that now catches it:** always run light_qc --gold on the bevel mask after any lighting/environment change, and view the bevel at 2x next to the previous round

**Evidence:** productions/tipsy_hybrid01/hero/probes/w28_warm, w29_c1, w29_c2
