---
title: Light that travels along strands fails every geometry check that finds strands by a luma threshold: prove the geometry with the light off
date: 2026-12-03
discipline: qc
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF blocking v13 added comet packets that dim the strands to 15-20 % of brand level between heads. Two geometry checks failed for the first time: PLAN-COMB-EVEN 0.829 (spacing CV, peaks of the luma profile > 40; limit 0.08) and PLAN-ROLL-COVER 0.7176 (lit share > 40 on the planned centres; limit 0.97). VID-PAN-KICK also gained frames (f239-240, f278) that the camera's own track does not have.

**Cause (verified):** The checks find strands by luma > 40, so a strand dimmed between packets reads as a missing strand (a gap twice as wide, a dark centre), and phase correlation reads packets running along the strands as a global pan. Same script, same frames, packets off (SF_PLAN_SET COMB_PULSE_A 0): COMB-EVEN 0.015-0.036 and ROLL-COVER 0.990-1.000 on 11 frames; the pan estimate at f239-240 and f278 drops from 45-71 %W/s to 0.2-0.3.

**Fix:** Judge geometry on a render of the same frames with the light effect switched off (a plan override, diag/nopk), and report the light's own effect separately; propose amended checks (geometry on the packets-off render, or a threshold below the dimmed level) for the Director, never change a limit silently.

**Check that now catches it:** productions/micaf_ident01/stages/blocking/v13/diag/check_fails.py -> check_fails.txt; diag/check_kicks.py -> check_kicks.txt

**Evidence:** productions/micaf_ident01/stages/blocking/v13/diag/check_fails.txt
