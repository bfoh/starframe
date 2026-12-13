---
title: Counting connected components at a luma threshold miscounts fading streaks: they break into 1 px specks
date: 2026-12-01
discipline: qc
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF blocking v04: PLAN-BAR-ONEBYONE (largest one-frame drop in lit components, f167-179) read 18-19 although the sheet shows the bars going out about one a frame; f172 had 25 components, 17 of them 1-3 px

**Cause (verified):** A streak fading through the threshold (luma > 40) is lit only where it overlaps glow or other bars, so one bar becomes many tiny components for a frame or two; the count jumps up and down, and the 'drop' is the specks vanishing

**Fix:** Count after a 1 px dilation (or ignore components under ~6 px) and say which; report the raw count beside it rather than silently replacing a recorded check

**Check that now catches it:** stages/blocking/v04/diag/v04_diag.py: dilated counts f166-180 = 8,8,8,8,9,8,7,7,7,6,5,4,3,2,1 (largest drop 1) vs raw largest drop 18; v03 dilated largest drop 6

**Evidence:** productions/micaf_ident01/stages/blocking/v04/BLOCKING_V04_REPORT.md section 2
