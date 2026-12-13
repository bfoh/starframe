---
title: A light-blade field read as a cross-hatched net until every blade followed one direction along a dark channel
date: 2026-11-30
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF storyboard panel A6 ('inside the cut'): 560 emissive blades placed uniformly around the travel axis at 44/54/58 deg plus one third at -46 deg rendered as a lattice of crossing lines, with no corridor and no vanishing point. A second version (an elliptical ring, 1 in 8 at -46 deg) still crossed the centre, because long blades placed off-axis cross the axis in projection.

**Cause (verified):** Two crossing orientations make a grid. Blades whose length is greater than their distance from the axis cross the centre whatever their placement.

**Fix:** Slot mode in productions/micaf_ident01/storyboard/scripts/sb_build.py blade_field(slot=55): blades lie on two walls either side of the axis, offset perpendicular to the slash direction, long axis within 3-4 deg of it, only 1 in 8 at 44 deg. Colour follows depth (crimson near, white-gold far), so the stream reads as heading somewhere.

**Check that now catches it:** Render A6 with slot=None and with slot=55 at 480x200 and compare. Observed by eye, 30 Nov 2026: the first reads as a net, the second as one diagonal stream. No numeric check yet; a structure-tensor orientation histogram would make it measurable.

**Evidence:** productions/micaf_ident01/storyboard (test renders of 30 Nov 2026, then panels/A6.png)
