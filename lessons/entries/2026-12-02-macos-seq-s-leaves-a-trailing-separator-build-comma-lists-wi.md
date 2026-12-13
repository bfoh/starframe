---
title: macOS seq -s leaves a trailing separator; build comma lists with paste -sd, -
date: 2026-12-02
discipline: process
cause_status: verified
production: micaf_ident01
---
**Symptom:** blocking_a.py --frames $(seq -s, 128 156) failed with int('') (and --frames 128-156 is not accepted: frames_from takes all, every4 or a comma list).

**Cause (verified):** BSD seq -s, appends the separator after the last number too. VERIFIED by the error and by the fixed command.

**Fix:** FR=$(seq 128 156 | paste -sd, -)

**Check that now catches it:** The key-frame proofs in stages/blocking/v08/diag ran with it.

**Evidence:** productions/micaf_ident01/stages/blocking/v08/diag (xA, xB logs)
