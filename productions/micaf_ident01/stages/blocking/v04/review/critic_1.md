# Zero-context critic 1: MICAF ident 01, blocking v04
(The agent's report as returned, 1 Dec 2026. It read only CRITIC_BRIEF.md, strips/strip_01–04.png, onion.png,
motion.png and contact.png in this folder. Evidence, never approval.)

## Critic report: MICAF ident 01, Direction A "Light in the cut", blocking v04 (320x180)

I read only these files in /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v04/review/: CRITIC_BRIEF.md, strips/strip_01.png to strip_04.png, onion.png, motion.png and contact.png. I couldn't play review.mp4, so anything that depends on speed, rhythm or strobing is marked "needs normal speed". There is no score and no approval in this report.

A note on the motion.png frame numbers: I worked out the x-axis (frame 1 at the left edge, frame 360 at the right plot border) from two events I could see in the strips: the spark at f13 and the luma dropping to zero at the exit. Chart-derived frame numbers below are about ±3 frames.

---

### THE THREE MOST SERIOUS ISSUES

**1. f117–f146: the camera never seems to pass through the cut into a field of light beyond it.**
- OBSERVED:
  - f109–120: the solid white V builds a halo.
  - f121–123: the V's body turns into a pale, see-through wash that spreads over the faces.
  - f124–132: only thin white rim lines are left (the V, its stem and the lower slash). Both faces turn into slanted hatching (red on the left, gold on the right), and the hatching stays clipped inside the rectangle (contact f132).
  - f133–144: inside the V's arms is the darkest part of the block, with a little red hatching that continues the left face. It shows no separate deeper field of bars.
  - The thin rim lines are hard to see against the gold hatching on the right side.
  - f144–146: the rim leaves through the upper-left and then the lower-left corner. From f145 the frame is full of salmon, red and orange streaks, with a dark diagonal band at the top middle until about f150.
  - At no point does the rim frame a lit opening that the camera then crosses.
- Why it reads wrong (continuity and light): the faces breaking into streaks and the bar field look the same: same slant, same colours, same density. So "surface breaking up" and "window onto bars" merge into one striped texture, and the cut, which is the source of light, goes dark at exactly the moment it should open. The viewer sees a push into a striped rectangle, not a push through the light in the cut.
- INFERRED:
  - Either the bar field isn't visible through the V opening until the camera is past the plane of the mark, or something in front of it (the broken-up faces) covers it.
  - The aim point means the camera crosses the mark where the surface has already turned to streaks, so "through the cut" and "through the surface" can't be told apart.
  - The QC failure PLAN-ENTRY-STEP may refer to the visible change at f120 to f121 (a solid V becomes a wash). From the strip tiles I couldn't resolve a jump in scale; my edge readings are about ±2 px.
- Severity: **blocks**. This is the beat the direction is named after.
- Smallest test that would confirm it: render stills at f124, f132, f140 and f144 with the faces' breakup held solid (no streaks). If the inside of the V is still dark, the bar field isn't visible through the window. Alternatively, plot the mean luma inside the V mask against the mean luma of the faces for every frame from f110 to f146.

**2. f338–f351: six exit events squeezed into 14 frames (about 0.58 s), and the last spark lasts one faint frame.**
- OBSERVED:
  - f338: a black notch appears at the right face's top-right corner.
  - f339–340: the keystone area goes black as a diagonal band.
  - f340–344: the left face shrinks toward the lower left and the right face toward the right edge.
  - f340–345: the type dims away. I can't see letter-by-letter order at strip size.
  - f344–345: the lower cut goes out.
  - f345–347: the V shrinks to a wedge.
  - f348–350: the hairline shortens toward its lower-left end.
  - f351: a single faint dot at about the spark's f13 position (tile x≈72 vs 70).
  - f352–360: black.
  - The opening the exit mirrors took f13–f72, and the type alone took f254–f288 to build.
- Why it reads wrong (timing): each event gets about 2 frames, so the "way they came" reversal is likely to read as one collapse, not an ordered wind-down. The closing spark has much less presence than the opening one (f13–15, three frames, getting brighter). **Needs normal speed**.
- INFERRED: the exit keys are spaced for the build's order but not its time scale.
- Severity: **weakens**. It may block the bookend if it reads as a snap-off at speed.
- Smallest test that would confirm it: write out each exit event's first and last frame next to its build counterpart, and watch f330–360 at normal speed.

**3. f150–f180: the bars clear in groups rather than "one by one", and the single gold bar is alone for one frame before the cut.**
- OBSERVED:
  - f145–156: the frame is filled.
  - f156 to f157: the red bars are mostly gone and black background suddenly shows between orange and gold bars.
  - f158–168: the density keeps falling quickly.
  - f169–180: about 8 bars drop to 1, roughly one at a time, about 2 frames per bar.
  - Exactly one bar is visible only at f180. f178–179 still have a faint second bar, and f181 is the cut.
- Why it reads wrong (timing and legibility): "nearest first" is broadly shown (red, then orange, then gold), but only the last handful of bars go out individually. The "single gold bar is left" beat is the hinge into the second half and has almost no hold, so the bar widening at f181 may arrive before the viewer has registered it. This matches the PLAN-BAR-ONEBYONE failure.
- INFERRED: the bars' exits are timed in clusters, and the last bar's lone hold was not given its own frames.
- Severity: **weakens**.
- Smallest test that would confirm it: count bars per frame from f145 to f181 by thresholding the bright pixels and counting separate blobs. A one-by-one exit should step down one bar at a time. Then count the frames with exactly one bar.

---

### OTHER ISSUES

**4. The opening mark doesn't match the lockup mark (f73–f120 vs f253–f337).**
- OBSERVED: in the opening (contact f99) the red face is darker crimson and the orange face is a duller brownish orange. In the lockup (contact f262) both are brighter and more saturated. Size and centring do match: about 27% of frame width and centred, so it is a good bookend in scale.
- INFERRED: the faces are lit or exposed differently in the two halves. This matches PLAN-FACE-SAT.
- Severity: **weakens**. The same brand mark shows two colourways.
- Test: take the mean hue, saturation and value of each face with the same mask at f90 and f300.

**5. The cut widens with a one-frame jump, and the second cut lands at the same moment (f25–f30).**
- OBSERVED: f24–25 the hairline is still getting longer. At f26 it is suddenly a wedge, and the V-top triangle is complete by f28. The lower cut appears as a dot at f27 and a slash at f28, growing to f33. So the widening and the second strike overlap.
- Why it reads wrong: the hairline is never held at full length before it opens. The intent's "a second, lower cut strikes a moment later" becomes one combined pop with the widening.
- Severity: **weakens**.
- Test: plot the white-pixel area per frame from f20 to f34, split between the upper and lower cut.

**6. One-frame colour flicker on the hairline (f19).**
- OBSERVED: the halo is pink or magenta at f19 only. f18 and f20 are warm white.
- Severity: **polish**, but it may read as a flicker at normal speed.
- Test: sample the halo's hue for f17–f21.

**7. The entry into the bar field is the brightest moment in the film, and the "red near" bars look pink.**
- OBSERVED: the mean luma in motion.png climbs to its peak (0.484) at about f145, roughly 10 times the lockup level (about 0.05). In f145–150 the near bars look salmon or pink, not red. Frame-to-frame change is highest at about f150–157.
- INFERRED: the near red bars are bright enough to wash out. Thin bars at high frame-to-frame change, with no blur at this stage, risk strobing.
- Severity: **weakens**. Whether it reads as a flash and whether it strobes **needs normal speed**.
- Test: compare the saturation of the red bars at f146–150 with the lockup red. Measure how far a bar moves per frame against its width over f145–165.

**8. The keystone's colour turn (f241–247) and the white cut lighting (f248–252) take about 5 frames each.**
- OBSERVED: the bottom-to-top turn is visible from f243 to f246, and the cut lights as an outline at f248 before it fills. Both are present, but brief.
- Severity: **weakens or polish**. **Needs normal speed** to know whether they read as reveals or as flicks.

**9. The glint's glow goes outside the mark's outline (f291–f296).**
- OBSERVED: as the glint starts at the top-left of the V, a white bloom sits above the block's top edge (contact f295). The glint then spends about f290–303 on the V and about f304–336 on the shorter lower cut, so it seems to slow down on the second cut.
- Severity: **polish**. The glint's speed **needs normal speed**.
- Test: take the glow pixels outside the silhouette mask for f289–300, and track the glint's position per frame.

**10. Long near-static stretch (f73–~f110).**
- OBSERVED: the finished block grows only from about 44 to 50 px (of 160) over about 1.5 s. Nothing else changes until the halo starts at f109.
- INFERRED: this is the slow start of the accelerating push. It fits the intent on paper but may feel like a stall.
- Severity: **polish or weakens**. **Needs normal speed**.

**11. Wordmark hierarchy (f254–f337).**
- OBSERVED: MICAF is red and noticeably smaller (about 33 px wide in the 320 px contact tile). STUDIOS is orange and as wide as the mark (about 87 px), so the descriptor outweighs the name.
- Severity: **unknown**. Check it against the approved logo lock-up; if it matches the logo, ignore this.

**12. The keystone touches or is cropped by the top edge (f193–~f200).**
- Severity: **polish**. It is consistent with a close start to the pull-back.

---

### READING THE MEASURED QC AGAINST THE FRAMES (inferences)
- **CAM-EASE-ENDS-START (camera B):** from f181 the bar is already getting shorter while it widens, so the camera is moving from its first frame. That is what the intent asks for ("already pulling back"). The failure may be a conflict between the check and the intent, which is the Director's call.
- **VID-PAN-KICK / VID-PAN-SPEED:** the spikes in pan speed sit at about f181 (49.9 %W/s), about f184–186, about f200–216 and about f247–248. These match the cut, the keystone widening, the beams arriving and the cut lighting white. Objects appearing are being counted as pan; I see no camera jolts in the strips. To confirm, overlay camera B's curve on the chart for f180–190 and f245–250.
- **MEDIA-BLACK:** f1–12 (0.5 s) and f352–360 (about 0.38 s) are black, as the intent asks.
- **onion.png:** the bar-field streaks dominate it. They are straight parallel slants with no arcs to read. It also shows a black rounded rectangle over the lockup footprint that appears in no strip frame, so I treat it as an artefact of how the onion image is made, not a property of the film. I drew no conclusions from it.

---

### TIMELINE (observed)
- **f1–12:** black.
- **f13–15:** spark, a 1–2 px point slightly left of centre, getting brighter.
- **f16–25:** a hairline grows up and to the right from the spark, along the "/" line that later forms the V's right arm and stem, with a warm halo. Pink halo at f19.
- **f26–28:** the line jumps to a wedge, and the V's top triangle is complete by f28.
- **f27–33:** the lower cut strikes. Warm yellow tint f30–32.
- **f34–45:** the V and slashes hold, and the halo fades to crisp white.
- **f46–72:** the faces sweep in from left to right. A thin, detached red bar at the left edge (f46–51) reaches the V at about f55, and the orange fills the right side f61–72.
- **f73–~110:** the complete red-to-orange block with the white V and two slashes, centred, barely growing.
- **f109–120:** halo around the V; the right face starts to break up.
- **f121–123:** the V becomes a pale wash.
- **f124–132:** rim lines only; the faces become streaks clipped to the rectangle; the push is visibly speeding up.
- **f133–144:** the block overfills the frame; the area inside the V arms is dark; the rim exits.
- **f145–156:** the frame is full of salmon, red, orange and gold bars. Peak brightness at about f145.
- **f157–168:** red gone; orange and gold thin out quickly.
- **f169–180:** the last bars go out about one at a time; one bar alone at f180.
- **f181:** cut. The bar is in the same place but is now a flat, pale-cream, hard-edged shape.
- **f182–188:** it widens into the glowing keystone.
- **f189–216:** the pull-back. Red beams come from the lower-left corner (from f198), orange beams from the upper-right corner (from f203).
- **f217–228:** an M forms (red left piece, pale keystone, orange right piece), with ragged streak edges that clean up by about f226. The pull-back slows down.
- **f229–240:** the clean M holds.
- **f241–247:** the keystone turns orange from bottom to top. f246–247 show a solid M with black notches.
- **f248–252:** the white cut lights, outline first, then a halo that settles.
- **f254–288:** MICAF letter by letter; STUDIOS starts at about f261 while MICAF is still arriving.
- **f289–336:** a glint on the V, then on the lower cut.
- **f337:** the full lockup.
- **f338–351:** the exit, as described in issue 2.
- **f352–360:** black.

---

### AGAINST THE INTENT

**Shown:**
- A dark frame, then a spark (f1–15).
- A hairline along the cut's line (f16–25) that widens (f26–28). It is shown, but abrupt.
- A second, lower cut (f27–33). It is shown, but at the same moment as the widening.
- The faces fill with a sweep from left to right (f46–72).
- The push gets faster on screen (f85–144). The feel needs normal speed.
- A bright rim along the cut's edges (f124–144).
- The surface breaks into streaks of its own colours (f117–132), though the streaks stay inside the rectangle.
- The bar field fills the frame, and red goes out before orange and gold (f145–168).
- One gold bar, a cut, then it widens into a keystone with a glowing edge (f180–192).
- The camera is already pulling back (from f181).
- Red beams build the left piece from the lower left and orange beams build the right piece from the upper right (f198–228).
- The keystone turns to its colour from bottom to top, then the cut lights white edge first (f241–252). Both are brief.
- MICAF and STUDIOS letter by letter, overlapping (f254–288).
- A glint on the cut, then on the lower cut (f289–336).
- The exit in the stated order, and the hairline returns to its starting point (f338–351), but very compressed.

**Not shown:**
- The cut's inside opening like a window onto a field of slanted bars (f117–146): the inside is dark and looks like the faces.
- The camera passing *through the cut*: there is no frame where the rim surrounds the frame as an opening that the camera crosses.
- Bars going out "one by one" before about f169.
- A held "single gold bar is left" beat.
- A readable final spark (one faint frame).
- "Precision, a promise of light, a studio that opens stories": this can't be judged from stills. "Opens stories" depends on the window beat, which is missing.

**Needs normal speed:** whether the push's speed-up feels right, strobing in the bar field (f145–168), whether f181–188 reads as a pop, the length of the holds (f37–45, f73–110, f229–240), the glint's speed, the exit pace and the length of the opening black. There is no sound in the strips.

---

### MOST IMPORTANT SINGLE PROBLEM
From f117 to f146 the cut never reads as a lit window onto a deeper field of bars: its inside stays dark while the faces around it turn into the same streaks as the bar field, so the camera seems to push into a striped rectangle rather than through the light in the cut, which is the central idea of the film.
