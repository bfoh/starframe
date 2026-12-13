---
title: A new beat inside an existing effect inherits its thresholds: check every per-strand gate against the new beat's index range
date: 2026-12-03
discipline: direction
cause_status: verified
production: micaf_ident01
---
**Symptom:** v12 proof p1: black wedges beside the tunnel's vanishing point and empty lower corners, f204-236

**Cause (verified):** The gather hides strands with |k| above its index (30 before it starts, x 0.83 on the right side). The parallel wall never showed |k| above about 20, but the tunnel's near-horizontal rays carry |k| up to 90/3 = 30

**Fix:** Hold the gather off (index 1e3) while the tunnel is open; the gather starts at f250, when the tunnel has closed, so nothing outside the tunnel changes

**Check that now catches it:** For a new mapping of strand indices, print the index range on screen per frame and compare it with every threshold that reads the index

**Evidence:** productions/micaf_ident01/stages/blocking/v12/diag/p1_pchip_stopped frames f204-236; micaf_plan.comb_gather_key

**Second gate, found by proof p3 (3 Dec 2026, cause verified by render).** With the gather held off, black bands with a
vertical edge still sat beside V (f206-236). The strand growth mask lights strand k once its clock (held at 2.35 m)
passes |k| s + 0.46 m + 0.35 du, where du is the distance beyond the M's box: enough for the upright wall's |k| <= 26,
but rays with |k| = 29-30 lit only within about 0.25 m of the box. Holding the mask at 1 while the tunnel is open
(`vis = max(vis, tq > 0)`) removed them in proof p4 (f206, f216, f232, f236), and f188, f192 and f250 rendered
identical to p3. So the check above has to list every gate that reads the index, the growth clock included, not only
the one that failed first. Evidence: `productions/micaf_ident01/stages/blocking/v12/diag/sheet_p4_vs_p3.png`.
