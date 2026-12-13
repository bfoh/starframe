---
title: A rank-order check on hue fails a perfectly sorted burst when the brand gradient has hue plateaus
date: 2026-12-02
discipline: qc
cause_status: verified
production: micaf_ident01
---
**Symptom:** PLAN-BURST-HUE-ORDER as first written (Spearman of each 2-degree bin's median hue against its cosine, >= 0.9) could not be passed: a synthetic, perfectly sorted burst in the MICAF brand colours read 0.84-0.91 (median 0.88).

**Cause (verified):** The brand gradient holds one hue over its red third (bins 0-2, -1.2 deg) and at its orange end (24.7-25.0 deg); with +-0.5 deg noise, ties are ranked at random, so Spearman drops below 0.9 on correct work.

**Fix:** Measure order as the largest step back of a bin below the highest bin to its left (0 = in order), leave out by-design accents (the gold first strand, +-3 deg), and still report the Spearman. Amend before the render and disclose it.

**Check that now catches it:** productions/micaf_ident01/stages/blocking/v09/diag/hue_order_test.txt: 200 synthetic sorted bursts; Spearman median 0.88, step-back 0 on all.

**Evidence:** productions/micaf_ident01/stages/blocking/v09/V09_DESIGN.md
