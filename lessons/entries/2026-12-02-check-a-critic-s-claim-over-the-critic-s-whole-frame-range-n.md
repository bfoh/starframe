---
title: Check a critic's claim over the critic's whole frame range, not only the planned window
date: 2026-12-02
discipline: qc
cause_status: verified
production: micaf_ident01
---
**Symptom:** v06 report: critic 2's 'the meeting point climbs, then reverses' was marked CONTRADICTED ('it never climbs'). In v07 both critics raised it again, and the same measure run from f138 showed the point rising 17 px over f142-146 in v06 too.

**Cause (verified):** The v06 check started at f144, the first frame of the plan's vanishing-point window, while the climb happens over f142-145, during the dissolve. Re-running the identical least-squares measure (plan_qc._tensor) from f138 on v06's frames reproduced the climb.

**Fix:** Measure every critic claim over the full frame range the critic names (plus a few frames either side), not over the window a plan check uses; correct wrong verdicts in place with an erratum.

**Check that now catches it:** In the report's claim table, every verdict lists the frames it was measured on, and they cover the critic's range.

**Evidence:** productions/micaf_ident01/stages/blocking/v07/BLOCKING_V07_REPORT.md section 5; v06/BLOCKING_V06_REPORT.md (erratum)

**Update (2 Dec 2026, v08):** the size of that climb was itself partly the measurement. The 17 px is the all-edges fit (rims and faces included), and the strands-only fit zeroed the rims, which draws false edges. Re-rendered with the rims dark, v07's strands rise 2.9 px. See the lesson on zeroing pixels before a line fit.
