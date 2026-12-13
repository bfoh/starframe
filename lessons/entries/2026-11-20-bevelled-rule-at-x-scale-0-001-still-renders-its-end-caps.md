---
title: Bevelled rule at x-scale 0.001 still renders its end caps
date: 2026-11-20
discipline: modeling
cause_status: suspected
production: bench_homemade
---
**Symptom:** c1 v3: two specks (luma 29-30 on black) where the rules start, from frame 1; a critic flagged them

**Cause (suspected):** rule_draw scaled the rule to 0.001 in x before drawing; the bevelled end caps/sides keep their size in y/z (suspected; not isolated by a render with the rules hidden)

**Fix:** rule_draw keys hide_render until the draw starts

**Check that now catches it:** measure luma at the rule start points on f1 of c1 v4

**Evidence:** productions/bench_homemade/stages/motion/c1_letter_arrival_v3/review/CRITIC_A.md

**Result (MEASURED, c1 v4):** luma at both rule starts 1 at f1 and f20 (v3: 29-30). The fix works; the cause (end caps at x-scale 0.001) is still not isolated.
