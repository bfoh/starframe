---
title: A splice of proof frames into an old version measures the old frames with the new plan's windows
date: 2026-12-02
discipline: qc
cause_status: verified
production: micaf_ident01
---
**Symptom:** v08 proofs spliced into v07 (diag/composite.py): EMANATE-OUT 0.131 -> 0.060 and FACE-SAT 3 -> 4 on frames that were v07's own and unchanged.

**Cause (verified):** plan_qc reads some frame windows from the plan module (STRAND_FILL, FACE_LEVEL_A), which already held v08's values.

**Fix:** Trust a splice only for checks whose frames are all proof frames and whose windows did not move; get the rest from the full render.

**Check that now catches it:** Diff a splice's plan_qc against the base version's and explain every changed check outside the proof's frames.

**Evidence:** productions/micaf_ident01/stages/blocking/v08/V08_DESIGN.md (caution)
