# WB_01 technique cards: transferable principles, original equivalents

Each card has five parts:
- **the principle**;
- **the evidence** (label + numbers from ANALYSIS.md);
- **why it works** (INFERRED craft reasoning, not a claim about the makers' intent);
- **how to build an original equivalent** (Blender; EffectCraft only where 2D compositing fits);
- **what not to take**.

"Masterclass" points to the exercise in `../6_original_demonstrations/` that tests the card.

## Do not reproduce (Warner Bros. distinctive or protected elements)
- **Marks and objects:** the WB shield, its monogram, the lettered sash, the gold-and-blue shield pairing, the water
  tower, the Burbank lot.
- **The characteristic sequence:** magic-hour aerial over the lot → the lot reflected in the emblem's side → macro gold
  bevels against blue sky → emblem pulled back over cumulus into a centred hold with a corporate tagline.
  - The reflection device is DOCUMENTED as "a respectful nod to the prior Warner Bros. motion logo". It is part of
    their lineage, not a generic trick.
- **Look and sound:** the gold-to-platinum material change (2020) and the star glint at the shield's top edge as a
  signature look; any music.

---

### TC-01 One unbroken journey from a place to the mark
- **Evidence:**
  - MEASURED: no hard cut in 14.08 s; the frame-by-frame check across the passage was continuous.
  - DOCUMENTED: "the camera flies past the iconic water tower … the lot transforms into a reflection".
- **Why it works:** the audience never leaves the camera's point of view, so the mark feels discovered in a real space
  rather than presented.
- **Original equivalent:**
  - One Blender camera, one continuous path through one built place.
  - Transitions happen in-camera (occlusion, reflection, light), not in the edit.
  - Plan it as a single shot with beats, and measure it with camera_qc as one track.
- **Do not take:** their places and their transition order.

### TC-02 Foreground occlusion as a transition
- **Evidence:**
  - OBSERVED: a near object enters from frame left at about 3.5 s and fills the frame by 3.9 s.
  - MEASURED: warm ratio R/B peaks at 3.92 when it fills the frame.
- **Why it works:** a full-frame close surface is a natural wipe. It hides the change of world and resets the eye's
  scale.
- **Original equivalent:** a sculptural element of our own scene passes very close to the lens (dark stone, a fin of
  the set), and the next beat is revealed behind it.
- **Do not take:** the emblem's side reflecting the previous place (WB lineage device).

### TC-03 Abstract first, whole later (delayed recognition)
- **Evidence:**
  - OBSERVED: macro bevels with no complete letterform (4.75–5.75 s).
  - Fragments of lettering at about 5.5 s; the shield recognisable at about 6.75–7.0 s.
  - MEASURED: the whole mark is in frame at ≤ 8.04 s (57 % of the running time).
- **Why it works:** the viewer assembles the mark from parts, so recognition is an event, not information.
- **Original equivalent:**
  - Frame so tight that only edges and bevels read.
  - Then pull back, or change light or viewpoint, until the silhouette closes.
  - Measure readability per frame (shape IoU against the final silhouette).
- **Masterclasses:** A (form) and C (recognition).

### TC-04 Bevels designed to carry travelling glints
- **Evidence:**
  - DOCUMENTED: "Detailed studies explored how to best add subtle bevels, curvature and details … to ensure that the
    shield caught beautiful reflections and glints as it moved".
  - OBSERVED: highlights slide along the bevel edges in the macro passes.
- **Why it works:**
  - A bevel is a narrow band of changing normals.
  - When light or camera moves, the highlight travels along it and draws the form's edges one at a time.
  - Without bevels, edges are black or white lines.
- **Original equivalent:**
  - Chamfers sized for the shot (not for the object), plus surface detail visible only in grazing light (lathe rings,
    tool marks).
  - A long strip light whose angle changes slowly across the shot.
  - Measure the highlight area per frame (light_qc LIGHT-HIGHLIGHTS) and check that it moves.
- **Masterclass:** A.

### TC-05 An ease-out approach with no visible stop
- **Evidence:**
  - MEASURED: the emblem's screen size approaches its final value as an exponential, τ = 0.68 s (R² 0.977).
  - Fastest 91 %/s at 6.71 s; within 1 % of final at 10.42 s.
- **Why it works:**
  - An exponential approach always slows and never jolts.
  - The eye feels the mark "arrive" without a mechanical stop.
  - Most of the deceleration is spent where the mark is already legible.
- **Original equivalent:**
  - Drive the camera with an exponential or critically damped approach (`starframe.easing.spring_follow` with ζ = 1,
    or `ease_out_expo`) instead of a symmetric ease.
  - Verify the end speed with camera_qc CAM-EASE-ENDS, and plot speed and acceleration.
- **Masterclasses:** B (camera), C (arrival).

### TC-06 Recognise early, then present
- **Evidence:**
  - MEASURED: full mark at ≤ 8.04 s; tagline 9.46–10.08 s; hold from 10.42 s.
  - About half the film comes after the mark is legible.
- **Why it works:** recognition is the climax, and the remaining time lets it register and be admired. A reveal on the
  last frame leaves no time to read it.
- **Original equivalent:** budget the timeline so the full read lands at about 50–60 % of the running time, then settle
  and hold.
- **Masterclass:** C.

### TC-07 A living hold
- **Evidence (MEASURED):** in the last 2 s the mark's scale changes ±0.24 %, while the sky's scale changes 3.1 % over
  3.5 s.
- **Why it works:** a perfectly frozen frame reads as a still or a paused player, while a slowly evolving background
  keeps the frame alive without the mark moving.
- **Original equivalent:**
  - Lock the mark (and camera).
  - Animate something far and soft: drifting haze, slowly travelling light, a turning light gobo.
  - Keep the mark's screen motion under 0.5 % (measure it).
- **Masterclass:** C.

### TC-08 A colour-temperature arc that tells the story
- **Evidence (MEASURED, warm ratio R/B):** 1.47 (place) → 3.92 (the passage) → neutral at 7.38 s → 0.69 (hold).
- **Why it works:** one global change (warm, intimate, earthbound → cool, open, elevated) marks the journey's chapters
  without a cut.
- **Original equivalent:**
  - Plan a colour key per beat before lighting (Blender Studio: "a color key or a set of lighting guidelines").
  - Move the light or its colour continuously.
  - Measure R/B per frame.
- **Masterclass:** A (a light change as the reveal).

### TC-09 Small, centred, generous
- **Evidence (MEASURED):** in the hold, the mark's widest part is 25.6 % of the frame width and centred (x 0.503); one
  supporting line of type below it.
- **Why it works:** a confident mark doesn't need to fill the frame. The negative space reads as scale and calm.
- **Original equivalent:** final hero at about 25–35 % of the width, centred, with a deliberately designed surround (a
  set, not empty black).
- **Masterclass:** C.

### TC-10 Scale from detail at many sizes, plus atmosphere
- **Evidence:**
  - DOCUMENTED: "numbers on the sound stages, a red carpet … mist rising".
  - OBSERVED: hundreds of roofs fading into haze; a foreground giant cropped by the frame.
- **Why it works:** the eye judges size by known-size details (doors, steps, people) and by aerial perspective. One
  huge object with no small detail reads as a model.
- **Original equivalent:**
  - Steps (0.17 m risers), a human figure (1.8 m), paving joints, panel courses.
  - Distant repeats of the hero form fading into mist.
  - The camera starts at eye height.
- **Masterclass:** B.

### TC-11 Movement with physical life (a gentle bank)
- **Evidence (MEASURED):** +2.6° cumulative roll over 3 s in the aerial; the background pans at about 3.2 %W/s.
- **Why it works:** a flying camera that banks slightly reads as a body in air, not a rig on rails.
- **Original equivalent:**
  - A small roll that follows the path's curvature (≤ 3°), eased.
  - Declare it in the plan so camera_qc CAM-ROLL checks it with the intended limit.
- **Masterclass:** B (optional; off by default).

### TC-12 Process: look-dev before story, turntables, reflection tests, a managed colour pipeline
- **Evidence (DOCUMENTED):**
  - bevel "studies";
  - turntable renders "to ensure they held up to careful scrutiny";
  - "Multiple reflection maps were tested";
  - ACES "gave us more control over the look of the renders in DI".
  - The 2020 page also shows the emblem on black in bevel look-development stills (OBSERVED).
- **Original equivalent:**
  - Every hero object gets a neutral-black look-dev still and a turntable before it goes into a scene.
  - Lighting tests are compared side by side.
  - Keep one view transform for the whole production (Filmic in Blender 3.6) and grade after.
