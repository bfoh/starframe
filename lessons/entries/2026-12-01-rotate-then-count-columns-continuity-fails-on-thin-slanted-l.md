---
title: Rotate-then-count-columns continuity fails on thin slanted lines
date: 2026-12-01
discipline: qc
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF v05 PLAN-STRAND-CONT: NF_01's continuity metric (lit share of lit columns after turning the frame upright) read 0.64 on v05's strand wall, which looks continuous.

**Cause (verified):** Strands 1-2 px wide at 54 deg: a measured angle off by ~0.7 deg shifts the line across several columns over its length, and the rotation blurs it. VERIFIED: the same metric gives 0.58 on synthetic, perfectly continuous 0.8-2.2 px lines at 53.7 deg.

**Fix:** Use an angle-free measure: the share of lit px in 8-connected shapes that touch two different borders of the picture. Calibrated: continuous 1.00, dashed 0.03 at 54 and 90 deg. Run the same metric on the reference to compare.

**Check that now catches it:** Before trusting any new pixel metric, run it on a synthetic image where the answer is known (continuous and dashed lines at the real width and angle).

**Evidence:** productions/micaf_ident01/scripts/plan_qc.py v13_checks; 1 Dec 2026
