---
title: An eased move contributes nothing on its start frame: start it one frame early to avoid a dip
date: 2026-12-02
discipline: animation
cause_status: verified
production: micaf_ident01
---
**Symptom:** v07 proof 1: the bundle's turn peaks at 7.1 deg/f at f166, then the angular speed dips to 2.5 at f167 before the roll's 5.5 at f168 (PLAN-ROLL-CONT 0.46), although the roll was keyed to start at f167.

**Cause (verified):** The roll's value at its own start frame is 0 by definition (1-(1-u)^2.25 at u=0), so its first visible step is on the frame after; the hand-over gap was one frame wider than designed. Moving the start to f166 gave 7.1, 6.3, 5.3, 5.1 deg/f with no dip (proof 2, ROLL-CONT 1.0).

**Fix:** When one move must take over from another without a stop, key the second to start one frame before the first's last strong frame.

**Check that now catches it:** PLAN-ROLL-CONT: smallest angular speed between the turn's peak and the next, over the smaller peak, >= 0.5.

**Evidence:** productions/micaf_ident01/stages/blocking/v07/V07_DESIGN.md (key-frame proofs table)
