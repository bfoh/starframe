---
title: Sort colours by screen position at the frame the audience reads them, not after a push
date: 2026-12-01
discipline: animation
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF v05 strand wall: colours not sorted across the frame (hue-vs-position |Spearman| 0.34; NF_01 0.67-0.84); the wall read mostly crimson.

**Cause (verified):** Colours were ranked by on-screen position at f196, after a push-in that moves strands of different depths by different amounts (parallax), and only strands on screen at f196 were ranked. The rest fell back to another order. VERIFIED with a plain-Python replica of the builder (same seed): Spearman -0.14..-0.26 as built, -0.88..-0.91 when ranked at f184.

**Fix:** Rank every member of the group at the frame where the sorted look must read (before the push), including members off screen at the reference frame.

**Check that now catches it:** PLAN-STRAND-ORDER: |Spearman| of hue against the across position on the settled wall >= 0.6 (v05 after the fix: 0.89).

**Evidence:** productions/micaf_ident01/scripts/blocking_a.py strand_act; 1 Dec 2026
