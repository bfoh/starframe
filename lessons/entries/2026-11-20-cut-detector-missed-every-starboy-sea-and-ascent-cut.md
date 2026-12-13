---
title: Cut detector missed every STARBOY sea and ascent cut
date: 2026-11-20
discipline: qc
cause_status: verified
production: 
---
**Symptom:** video_motion found 0 of 4 cuts at 529/565/601/637; pan statistics included cut frames

**Cause (verified):** One global threshold (median + 8 MAD = 43 levels) inflated by busy shots; the cuts changed 15-31 levels

**Fix:** Add a local-jump cue and a phase-correlation-collapse cue; pass --cuts when the edit list is known

**Check that now catches it:** test_film_qc CutDetection; re-run on r12d finds 469, 529, 565, 601, 637, 691, 727

**Evidence:** case-study citation check, 20 Nov 2026
