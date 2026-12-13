---
title: The element a cut hangs on must be traceable for the whole beat before the cut, not introduced just before it
date: 2026-12-02
discipline: direction
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF v08: both zero-context critics' main problem was that the lone gold strand the cut matches 'appears rather than being arrived at'; the wall around it went out without visibly closing in on anything.

**Cause (verified):** The lone strand (LastBar) is a separate object keyed visible only from f189 (LAST_BAR_T0); until then a red wall strand held its line (hue 10-15 deg, f176-189), and gold was on the line only from f194 (MEASURED). The burst's gold strand left the frame at f160-166. Smoothing the gather in v08 removed the competing problem (the f186 collapse) and exposed this one.

**Fix:** Give the match element a continuous, distinct presence (colour, brightness, position) from the start of the beat that leads to the cut, and let the surrounding elements resolve toward it without a spatial gap; prove it with a per-frame trace before rendering the whole film.

**Check that now catches it:** PLAN-GOLD-TRACE (proposed V32): gold-hue px on the lone strand's line on every frame f170-198; PLAN-GATHER-CLOSE: the lit wall's distance from the gold line never steps in by more than 25 px a frame.

**Evidence:** productions/micaf_ident01/stages/blocking/v08/BLOCKING_V08_REPORT.md section 5; diag/critic_checks_v08_b.txt, diag/gather_order.txt
