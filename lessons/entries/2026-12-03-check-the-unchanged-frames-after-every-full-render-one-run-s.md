---
title: Check the unchanged frames after every full render: one run's spark frames came out different
date: 2026-12-03
discipline: render
cause_status: suspected
production: micaf_ident01
---
**Symptom:** v10 render 5, second full run: f13-37 (the spark and hairline) differed from v09 by up to 67 code values (2893 px > 2) while the first run, render 4 and a re-render of the same frames alone all matched within 1-2

**Cause (suspected):** Unknown; the run had the same settings and log, with the load average rising 7 -> 19 during it. Suspected: something load- or ordering-dependent in the 4-sample + denoiser path on a tiny bright element

**Fix:** Compare unchanged frames against the previous version after every full run; re-render the differing frames alone, check them, swap them in and record the swap (diag/rerun_open, diag/fullrun_f13_37)

**Check that now catches it:** Re-render f16 and f23-25 alone: max 1 against v09; the full run's copies max 67

**Evidence:** productions/micaf_ident01/stages/blocking/v10/diag/rerun_open.log

**Second occurrence (v11 full run, 3 Dec 2026):** g283-284 (shot B, a dark dash on the red pillar) differed from
render 5's f235-236 by 38 / 61 px > 2, at most 101 / 145, while shot B's other 160 frames matched within 1. The scene
state at those frames matched render 5's; g282-285 re-rendered alone matched within 1, and all 105 new frames f142-246
re-rendered matched the full run exactly. The re-rendered pair was swapped in; the originals are kept in
`productions/micaf_ident01/stages/blocking/v11/diag/fullrun_g283_284/`. Cause still not established.
