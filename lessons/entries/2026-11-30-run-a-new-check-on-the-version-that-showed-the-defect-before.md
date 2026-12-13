---
title: Run a new check on the version that showed the defect before trusting its pass
date: 2026-11-30
discipline: qc
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF v02: the first tear check (frames until the bright area reaches 90 % of f32) passed v02 AND v01, whose cut visibly switched on in one frame

**Cause (verified):** the measured quantity (bright area) kept growing after the switch because glare spread, so the 90 % point arrived late in both versions; the check measured glare, not the opening

**Fix:** run every new proving check on the known-bad version first and keep it only if that version fails; replaced by the largest one-frame step of the bright area (v01 0.805 fail, v02 0.489 pass)

**Check that now catches it:** plan_qc.py on stages/blocking/v01 with report name plan_qc_v02checks: PLAN-TEAR-MAXSTEP, PLAN-JOIN-FLAT and PLAN-KEYSTONE-SCREEN all FAIL on v01

**Evidence:** productions/micaf_ident01 blocking v02, 30 Nov 2026
