---
title: macOS seq -s, leaves a trailing comma: build frame lists in Python
date: 2026-12-03
discipline: process
cause_status: verified
production: micaf_ident01
---
**Symptom:** A Blender proof render failed at once: int('') in frames_from

**Cause (verified):** BSD seq -s, prints a separator after the last number too (104,106,...,140,)

**Fix:** Build comma lists with python3 -c "print(','.join(...))" or strip the trailing comma

**Check that now catches it:** echo $(seq -s, 1 3) prints 1,2,3,

**Evidence:** productions/micaf_ident01/stages/blocking/v10/diag/p2.log (first run)
