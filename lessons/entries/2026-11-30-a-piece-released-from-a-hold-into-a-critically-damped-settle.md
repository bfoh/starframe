---
title: A piece released from a hold into a critically damped settle starts with an acceleration kick
date: 2026-11-30
discipline: animation
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF blocking v02 plan check: MOT-ACCEL-KICK on the Bridge at f223, one frame after it left its hold at f222

**Cause (verified):** (1 + w t) e^(-w t) starts with zero velocity but acceleration -w^2, so a piece that was still on the previous frame jumps from 0 to w^2; at a cut the jump is hidden, after a hold it is not

**Fix:** for a piece released from a hold use a minimum-jerk (quintic) travel, zero velocity and acceleration at both ends (micaf_plan.slide); keep the critically damped settle for pieces that start moving on a cut

**Check that now catches it:** motion_qc MOT-ACCEL-KICK empty for the piece (v02: [223] with settle, [] with slide)

**Evidence:** productions/micaf_ident01 blocking v02, 30 Nov 2026
