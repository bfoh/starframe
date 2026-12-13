---
title: A dark inside behind a black matte erases the window's outline: keep a lit band of the face as a frame
date: 2026-12-04
discipline: direction
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF B v03 proof 4: with the tunnel mouth dark, the dissolving M stopped reading as an M from f80: only a cloud of lit panes floated in black; the M-shaped opening could not be seen.

**Cause (verified):** The matte around the opening is black and the open inside is now black too, so nothing marks the opening's edge once the face has dissolved. Verified by proof 5: the same scene plus a 14 px rim of the face along the outline brings the M back on every window frame (f72-98).

**Fix:** When the inside of an aperture is dark, keep a band of the face (here 2.5 cm, 2.8 % of the mark's width) along the outline as a frame while the rest dissolves; or keep the inside lighter than the surround.

**Check that now catches it:** On every window frame, the outline must be visible: a non-black band along the aperture's edge, or a value step of >= ~30/255 between inside and surround.

**Evidence:** productions/micaf_ident01/stages/blocking/B_v03/proof4 (no rim) vs productions/micaf_ident01/stages/blocking/B_v03/proof5 (rim); scripts/blocking_b3.py RIM_PX
