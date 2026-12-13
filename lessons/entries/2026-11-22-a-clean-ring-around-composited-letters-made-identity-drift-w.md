---
title: A clean ring around composited letters made identity drift worse, and a ring test that refills from Blender is circular
date: 2026-11-22
discipline: qc
cause_status: verified
production: tipsy_hybrid01
---
**Symptom:** Composite v3 (6 px clean ring refilled from the plate) measured HQ-IDENTITY 3.54 px against 1.86 px for v2 without a ring; a corner highlight vanished at f40. An earlier test had claimed the ring cut drift 1.53 -> 0.15 px.

**Cause (verified):** The ring wipes Blender's own bevel glints and motion-blur trails that extend past the 50 % mask, and refilling from the plate pulls in plate texture. The earlier test refilled the ring with Blender pixels, so it measured Blender against itself.

**Fix:** composite_identity.py --clean-ring default 0, marked experimental. Validate any repair against the plate it will really use, never against the reference it is compared with.

**Check that now catches it:** hybrid_qc on composites v2 and v3 from the same simulated plate (review/SIM_COMPOSITE_VALIDATION.md).

**Evidence:** productions/tipsy_hybrid01/review/SIM_COMPOSITE_VALIDATION.md
