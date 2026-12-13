---
title: The structure tensor misreads the angle of thin anti-aliased lines by up to 1.5 deg: fit each strand's principal axis instead
date: 2026-12-03
discipline: qc
cause_status: verified
production: micaf_ident01
---
**Symptom:** v10 PLAN-COMB-ANGLE failed at 0.8 deg on strands built at exactly 54.97 deg (tensor 55.7-55.8 deg on f130-172)

**Cause (verified):** On 1.5-px anti-aliased lines the 3x3 gradient structure tensor is biased away from 45 deg: synthetic lines of known angle read 30->28.7, 45->45.2, 54.97->56.1, 60->61.5 deg (8x supersampled, 8 and 10 px spacing). Per-strand PCA on the same frames reads 54.96 deg (p10-p90 54.94-54.99)

**Fix:** Measure line angles by fitting each lit strand's principal axis (plan_qc._line_fit); keep the tensor only for coarse orientation of wide textures. Earlier strand-angle checks that used the tensor (v05-v09 STRAND/FLOW angles) carry this bias of up to +-1.5 deg

**Check that now catches it:** Draw synthetic lines of known angle at the frame's width and spacing and run the angle check on them before trusting it on renders

**Evidence:** productions/micaf_ident01/stages/blocking/v10/diag/angle_test.txt
