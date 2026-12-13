---
title: Open a move's check where the move starts to act, not where its keys start: an overlapping beat fails it
date: 2026-12-03
discipline: qc
cause_status: verified
production: micaf_ident01
---
**Symptom:** v11 PLAN-ROLL-COVER read 0.905 at f150, the roll's first key, as if the roll had left part of the wall dark

**Cause (verified):** The roll was keyed to start while the wall was still unfolding (overlap by design); at f150-152 the roll had turned 0.00-0.03 deg and the shortfall was the unfold: the same measure on render 5, which has no roll, read 0.9056 / 0.9577 / 0.9901 against v11's 0.9052 / 0.9577 / 0.9893

**Fix:** Start the window at the first frame the move has a measurable effect (here a turn >= 0.1 deg, f153), and run the same measure on the previous version over the overlap to separate the beats

**Check that now catches it:** PLAN-ROLL-COVER window f153-226, every frame: 1.0

**Evidence:** productions/micaf_ident01/stages/blocking/v11/diag/check_cover_gather.py
