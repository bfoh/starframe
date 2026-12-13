---
title: Removing an element that crossed the frame can expose a stall when what remains runs along the camera's travel
date: 2026-12-02
discipline: camera
cause_status: verified
production: micaf_ident01
---
**Symptom:** v09 render 2: both critics called f139-144 a stall; per-frame change f141-143 fell to 7.8, 5.8, 5.0 (v08 12.6, 11.7, 10.6) although camera A was unchanged.

**Cause (verified):** V33 took the white rims out with the faces; in v08 the rims crossing the frame carried the change. Strands parallel to the dolly project to fixed lines through the vanishing point, so they barely change on screen.

**Fix:** Before removing a moving element, measure the per-frame change it carried; give the remaining picture motion along the travel (pulses streaming toward the lens: amplitude 0.35 -> 0.6, f138-150, proof g2: 10.8, 9.1, 8.2).

**Check that now catches it:** Per-frame mean |dY| f130-150 on v08, render 2, proofs g1 and g2 (V09_DESIGN.md, render 2 -> render 3).

**Evidence:** productions/micaf_ident01/stages/blocking/v09/V09_DESIGN.md
