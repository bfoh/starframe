---
title: Strands that run toward the lens need cone geometry to keep a constant screen width
date: 2026-12-01
discipline: modeling
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF v06 proof 1: strands leaving the mark's face toward the camera, built with a constant width in metres, became 5-20 px wedges near the lens and reached the frame edge at once.

**Cause (verified):** Perspective: a constant physical width grows on screen as 1/distance, so a strand that runs from the face (about 2 m) to 0.25 m from the lens widens about 8x along its length.

**Fix:** Make each strand a cone with its apex at the camera (width proportional to its distance from the camera, along the rig's local axis), so it keeps 1.0-2.2 px from root to lens; a shape key returns it to a constant physical width where it must (the wall).

**Check that now catches it:** Render the strands at the crossing frames and measure perpendicular width profiles along each strand: the width at the root and near the lens should match within 1 px (proof 2 onward).

**Evidence:** productions/micaf_ident01/stages/blocking/v06/V06_DESIGN.md (proof table), _proof1 frames
