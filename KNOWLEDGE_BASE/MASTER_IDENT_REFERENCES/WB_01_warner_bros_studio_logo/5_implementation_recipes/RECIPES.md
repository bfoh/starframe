# WB_01 implementation recipes: original equivalents in Blender 3.6 (EffectCraft where 2D fits)

The recipes are built and exercised in `../6_original_demonstrations/scripts/academy_mc.py` (MC-A/B/C).
- Every number below is either a design parameter (DESIGN) or a measurement of our own proof (MEASURED; see each
  masterclass README).
- None of them claims what Devastudios used. The reference's numbers live in `../4_verified_filmmaking_principles/`.
- Status: **proven on screen only when the Director approves the masterclass.** Until then these are working recipes,
  not house rules.

## R-01 Grazing reveal of a sculptural surface (cards TC-03, TC-04, TC-08). MC-A
- **Build:**
  - A lathe-turned object: `revolve()` of an (r, z) profile with 45° chamfers (DESIGN 3.5 cm on a 6 m medallion,
    i.e. 0.6 % of the diameter) on every convex edge, auto-smooth 30°.
  - Fine detail that only grazing light shows: concentric "lathe rings" as a bump from `sin(2π·36·r)` in object
    coordinates (`metal_lathe()`).
- **Light:**
  - One long strip (`area_light(..., size=0.5, size_y=8)`) rotating about a vertical axis **on the object's frontmost
    plane**, from +1.5° to +40° off that plane, min-jerk over 5 s.
  - At low angles only the rays that clear the far rim reach the near risers, so the terraces light one by one from the
    outside in.
  - Then a cool rim, and a late soft fill to open the whole form.
- **Measure:**
  - Per-frame lit share and highlight share inside an ID mask.
  - The lit pixels' radius back-projected onto the face plane (`mc_measure.py --mc A`).
- **Pitfall (VERIFIED in the 22 Nov 2026 probes):**
  - With the pivot through the object's centre plane, the strip sat behind the 1.2 m-proud rim, and the first 1–2 s
    rendered black.
  - Grazing angles must be measured from the frontmost plane, not the centre.

## R-02 Monumental crane move (cards TC-01, TC-05, TC-10, TC-11). MC-B
- **Scale cues** (DESIGN):
  - 12 risers of 0.17 m;
  - a 1.72 m figure 12 m from an eye-height (1.6 m) start;
  - 1 m paving joints and 1.5 m stone courses;
  - 20 repeats of the hero form along an avenue receding to 2 km;
  - quadratic mist from 30 m.
- **Composition:** the giant ends as a frame-right foreground with its top in frame, and the repeats converge to a
  vanishing point near the frame centre.
- **Camera:**
  - A cubic Bézier position path, with yaw and pitch interpolated by the same progress value (no target point sliding
    across 600 m).
  - Progress = a min-jerk guide over 5 s, followed by a critically damped spring: `spring_follow(…, zeta=1)`, ω 2.2.
  - Land exactly on the end pose by **dividing the curve by its last value**, not by forcing the last frames. A
    critically damped follower of a monotone guide never overshoots, so the scaled curve only decelerates.
    - VERIFIED, MC-B v1: forcing the last 8 frames (`exact_end_frames=8`) made the camera speed up from 0.033 to
      0.076 m/s at frames 184–187.
    - camera_qc flagged it as CAM-ANG-KICK at frame 186.
  - The result is a smooth start and an exponential arrival with no visible stop (the reference's screen-size approach
    measured τ 0.68 s).
  - `--timing linear` renders the constant-speed comparison.
- **Measure:**
  - camera_qc `--ease-ends --horizon up`;
  - speed and acceleration curves, eased against linear;
  - the projected figure and monolith heights (`mc_measure.py --mc B`).
- **Roll (TC-11):** `--opt bank=2` gives a sine-shaped ≤ 2° bank. Off by default, so camera_qc CAM-ROLL stays at its
  0.5° limit unless the plan declares it.

## R-03 Recognition by viewpoint alignment (cards TC-03, TC-05, TC-06, TC-07, TC-09). MC-C
- **Anamorphic split:**
  - Each fragment of an original mark is placed at its own depth by a homothety about the viewpoint H:
    `location = H + k (M − H)`, `scale = k` (`place_part()`).
  - From H every fragment projects exactly where it belongs; from anywhere else the mark is abstract.
- **Light as foreshadowing:** a spot on the H–M axis just behind H throws the complete mark as a shadow on the back
  wall before the camera arrives. The camera's critically damped arrival then closes the fragments over their own
  shadow.
- **Pitfalls:**
  1. **Inverse-square falloff gives the depths away** (VERIFIED by geometry). Fragments at 28–60 m from the light
     receive 2.25×–0.49× the light of the reference fragment. `--opt equalize=1` scales each fragment's albedo by
     (d/d_max)², which is forced-perspective scene painting, declared as such.
  2. **The light must sit on the axis, as close behind H as possible.** A 0.4 m vertical offset misaligns the
     fragments' shadows by up to 0.6 m (computed).
     - At 2 m behind H, the ring's own shadow still showed as a thin dark line inside it (Cycles look-dev, v1).
     - v2 uses 0.5 m behind H, which gives a mismatch of about 0.015 m.
  4. **Split the mark only where it already has a gap.** Splitting a continuous arc into fragments at different depths
     leaves a butt joint that the bevels draw as a line, even with a 2° overlap (OBSERVED, v1 Cycles look-dev).
     - v2 gives the ring a second opening and splits it there.
  3. **"Dark halo" inside the ring: not a defect** (MEASURED, 22 Nov 2026). The wall inside the ring is 109–110/255,
     the same as outside (99–106). It is simultaneous contrast against the white fragments. Measure before fixing.
- **Hold (TC-07):** the camera locks at H; a warm wall wash drifts 6 m in 7 s, so the frame stays alive while the mark
  is static.
- **Measure:** the recognition curve (bbox-normalised shape IoU against the final silhouette), the final width share
  and centre (TC-09: 25–35 %), and the mark and background motion in the hold (`mc_measure.py --mc C`).

## R-04 Recognise early, then present (TC-06)
- Plan the timeline so the full read lands at about 50–60 % of the running time.
- Spend the rest on settling (exponential arrival) and a living hold.
- In MC-C, the guide lasts 3 s of a 7 s shot; the shape IoU crossing 0.95 is the "recognition" mark (measured per
  proof).

## R-05 Supporting type over the hold (TC-06, TC-09). EffectCraft, 2D
- The reference's tagline fades from 10 % to 90 % contrast in 0.62 s (9.46 → 10.08 s, MEASURED), after the mark has
  read and while the camera is still settling.
- **Original equivalent:** set the client's line of type in EffectCraft (`layer.newText`, opacity keyframes 0 → 100 %
  over about 0.6 s with an ease-out) on a comp over the Blender hold, so the 3D render never re-renders for copy
  changes.
- **Not built** in these masterclasses: they carry no text, by design.

## R-06 Colour arc across the shot (TC-08)
- Plan the warm-to-cool (or reverse) arc per beat as a colour key before lighting.
- Move the light's angle and colour rather than grading in post, so reflections change with it.
- Measure the warm ratio R/B per frame (`mc_measure.py` logs it for every MC).
