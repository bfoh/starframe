---
title: Heliostats aimed across the field barely move from a face-up stow
date: 2026-12-04
discipline: animation
cause_status: verified
production: micaf_ident01
---
**Symptom:** Direction E test render: the 'wave of rising mirrors' was invisible; aimed mirrors looked the same as stowed ones.

**Cause (verified):** With the sun low behind the field and the target ahead, each mirror's normal bisects nearly opposite vectors, so the aimed mirror is only ~7 deg off face-up. A face-up stow and the aim differ by ~7 deg.

**Fix:** Stow face-down (bronze backs up) and turn over about the hinge (~173 deg), or put the sun on the target's side. Compute the stow-to-aim angle before choreographing a reflector move.

**Check that now catches it:** Render the same panel stowed and aimed; the mirrors' screen silhouettes must differ visibly (sb_e_firstlight.py E03).

**Evidence:** productions/micaf_ident01/storyboard/E_FIRST_LIGHT.md; _test_e/contact4.png vs contact5.png
