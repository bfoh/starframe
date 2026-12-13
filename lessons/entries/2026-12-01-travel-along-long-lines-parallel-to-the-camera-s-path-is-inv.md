---
title: Travel along long lines parallel to the camera's path is invisible: something else must move
date: 2026-12-01
discipline: camera
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF v06 f145-146: at the fastest moment of the push into the strands, two frames are almost identical (mean frame difference 1.4, against 13-59 around them); both critics called it a stop.

**Cause (VERIFIED, 2 Dec 2026):** Camera A moves 0.138 m per frame exactly along the push axis with no rotation, and the strands are long lines along that same axis, so their projections do not change. The bundle's turn was held until f146 and the faces and rims had just faded out, so nothing else changed. Reproduced and removed by test (v07 `diag/pulse_test/RESULT.md`): with only the turn's start moved to f143 (pulse off), f146 goes from 1.4 to 24.8.

**Fix:** v07 (V23): the bundle's turn starts at f143, overlapping the dissolve, on one monotone path (centripetal Catmull-Rom through the knots, progress by PCHIP of arc length, held exactly outside f143-173), so the vanishing point moves from f144 and its speed rises without a plateau. A faint travelling pulse along the strands (amplitude 0.35, wavelength 0.8 m) adds only 0.3-0.8 to the frame difference. v07 full render: PLAN-FLOW 14.3 (smallest, f138), f146 25.2.

**Check that now catches it:** Mean frame difference on every frame of the crossing and the tunnel (f138-165) >= 5 (PLAN-FLOW).

**Evidence:** productions/micaf_ident01/stages/blocking/v06/BLOCKING_V06_REPORT.md section 5
productions/micaf_ident01/stages/blocking/v07/diag/pulse_test/RESULT.md; v07/qc/plan_qc.md (PLAN-FLOW)
