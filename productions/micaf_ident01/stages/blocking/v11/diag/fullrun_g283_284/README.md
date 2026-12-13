# g283-284: the full run's frames, replaced

**What happened.**
- In the full v11 run (3 Dec 2026), g283 and g284 showed a dark dash on the red pillar: 38 and 61 px more than 2 code
  values from render 5's f235/f236, at most 101 and 145.
- Shot B's other 160 frames match render 5 within 1.

**Tests.**
- The scene state at those frames matches render 5's: objects, transforms, shape keys and animated material values.
- Re-rendered alone (`../rerun_283`), g282-285 match render 5's f234-237 within 1 code value.
- All 105 new frames, f142-246, re-rendered (`../rerun_sample`), match the full run exactly.

**What was done.**
- The re-rendered g283/g284 replaced the full run's in `frames/`.
- These are the full run's originals.

**Cause.** Not established. It is the same kind of event as render 5's f13-37 (v10/diag/fullrun_f13_37): an
isolated difference in a long run that a lone re-render does not reproduce.
