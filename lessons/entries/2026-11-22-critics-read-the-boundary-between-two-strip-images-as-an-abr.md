---
title: Critics read the boundary between two strip images as an abrupt camera change
date: 2026-11-22
discipline: qc
cause_status: verified
production: tipsy_proof02
---
**Symptom:** Both v6c critics called local f96->f97 the largest single step and asked whether it was a cut or a pop.

**Cause (verified):** review_pack splits the 168 frames into strip_01 (1-96) and strip_02 (97-168); comparing the last cell of one image with the first of the next exaggerates the change. The plan shows the T's projected height falling a steady 4.5-5.0 % per frame through global 236-243 (no step).

**Fix:** Measure the flagged pair from the plan (projected size per frame) or from the frames before acting; tell critics which frames sit at strip boundaries.

**Check that now catches it:** For any 'abrupt change' a critic reports at a strip boundary, compute per-frame projected size or frame difference across +-4 frames; a step shows as one outlier.

**Evidence:** productions/tipsy_proof02/review/critics/v6c_clay_specialist_critic.md, v6c_lit_specialist_critic.md
