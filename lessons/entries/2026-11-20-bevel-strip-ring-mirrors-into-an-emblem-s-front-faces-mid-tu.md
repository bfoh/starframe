---
title: Bevel strip ring mirrors into an emblem's front faces mid-turn
date: 2026-11-20
discipline: lighting-vfx
cause_status: verified
production: bench_homemade
---
**Symptom:** Emblem benchmark c2 v3: frames 57-86 pale, up to 2430 clipped px (f79), although the final frame passed every gold check; the look test had sampled frames 1,30,66,87 and missed the worst

**Cause (verified):** Single-light A/B at f79: ring off 0 px; glint off 2399 px; card off 2430 px. The strips sit around the subject for bevel highlights at the lock-up; at ~30-50 deg yaw the flat fronts mirror them

**Fix:** Ramp the ring in only as the turn ends (min_jerk, frames 100-144): 0 clipped px on 14 sampled frames 57-180, final frame unchanged. Look tests must sample the whole turn, and a full clip scan follows every render

**Check that now catches it:** clip scan of all frames after render; light_qc --gold on the last frame

**Evidence:** productions/bench_homemade/stages/motion/c2_emblem_reveal_v3, c2_looktest_ringramp
