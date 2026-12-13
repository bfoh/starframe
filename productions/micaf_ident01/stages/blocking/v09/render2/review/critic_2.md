<!-- Saved by the main session, word for word, from the critic's hand-back: the critic's session could only read files.
     The critic opened only CRITIC_BRIEF.md, strips/, onion.png, motion.png and contact.png. -->

**Three most important issues (the critic's summary):**
1. **f141–147 stall, then a jolt at f148.** The camera passes through the mark, the picture holds almost still for about 6 frames, then the turn and roll starts at full speed. The intent says the motion never pauses. (blocks)
2. **f148–194 is too fast and the point wanders.** Pan speed is off the top of the chart for about 46 frames. The point the strands meet at rises from the bottom edge and then jumps right; it does not drift down through the centre. Motion energy has two peaks instead of "quickly at first and slowing". Strobing is likely. (blocks or weakens; check at 24 fps)
3. **f186–199 the strands do not clear toward a gold strand.** Most of the wall disappears at once in f187, not from the outer edges inward. No gold strand can be picked out in the wall. The last strand sits still for f196–199. The gold line from f105 is not followed through to the middle piece. (weakens)

---

# Critic 2: MICAF ident 01, blocking v09 (320x180)

Every frame was read at strip scale (about 160x90 per cell). Positions are approximate fractions of frame width (W) and height (H). onion.png overlays the whole piece and is too cluttered to read arcs. Its only useful signal is that the strand bursts meet at several separate points (red toward left/centre, orange at the lower right). No scores and no approval.

## Issues (in order of importance)

### 1. f139–148: the pass into the strands stalls, then jolts (blocks)
- **OBSERVED:**
  - The faces have gone by f139.
  - f141–147 are nearly the same picture: a fan meeting at the bottom centre (about 0.47 W, 0.95 H) and the same empty dark band across the top 10–15 %.
  - In motion.png, frame-to-frame change reaches a local low near f146, then steps up to about 0.15–0.20 at f148.
  - Global pan speed is about 0 through f147, then goes off the chart (over 259 %W/s) at f148.
- **INFERRED:** The push through the mark eases out, and the turn and roll begins about 6 frames later at full speed. Two moves are placed end to end with a gap, not overlapped into one.
- **Against intent:** "the camera passes into them without the motion ever pausing".
- **Smallest test:** Plot per-frame camera translation and rotation speed for f125–160. A single continuous move has no near-zero dip in f140–147 and no step at f148.

### 2. f148–194: turn and roll at off-chart speed, two energy peaks (blocks or weakens; real-time check needed)
- **OBSERVED:**
  - Pan speed stays off the chart from f148 to about f194, and the red dashed flags fill the same range.
  - Frame change has two peaks (about f154 and f171) with a dip around f164.
  - Mean brightness falls from 0.377 (f148) to about 0.13 (f160).
  - Adjacent frames f155–165 share little picture.
  - Strand angle, estimated from the thumbnails: about -15° (f164), 0° (f168), +15° (f172), +35° (f180), about 50° (f186). The single strand is still steepening at f193–199 (about 48° to 55°).
- **INFERRED:**
  - The roll does not visibly slow toward a held slant; it keeps rolling into the cut.
  - The second peak suggests it speeds up again after f164.
  - Thin strands moving this far per frame are likely to strobe at 24 fps.
- **Smallest test:** Measure the main strand angle per frame (Hough or structure tensor) for f160–199; the rate of change should fall steadily. Then watch review.mp4 f145–200 at 24 fps for strobing.

### 3. f139–164: the meeting point does not "drift down through the centre" (weakens)
- **OBSERVED (approximate):**
  - The point sits at the bottom centre for f139–147.
  - It rises toward mid-frame for f149–152.
  - It drifts lower-left for f153–156.
  - It is at about 0.6 W at f157 (this is a row boundary, so check it).
  - It leaves past the right or bottom edge by f162–164; contact f164 shows it off-frame right.
- **INFERRED:** The point starts low and climbs, the reverse of the intent, then crosses sideways. The measured PLAN-VP-MONO fail is consistent with this.
- **Smallest test:** Track the meeting point per frame (median of line intersections) for f139–164 and plot its x and y.

### 4. f186–199: the wall does not clear toward the gold strand, and the last strand sits still (weakens)
- **OBSERVED:**
  - f186 is a full wall. At f187 more than half the strands are gone and the rest are dimmer, all in one frame.
  - For f188–191 the remaining strands are spread across the whole width, not pulling in from the outer edges.
  - f193 has 3 strands, f194 has 2 and f195–196 has 1 (this part is one at a time).
  - No strand in f166–186 can be picked out as gold. The last one turns pale gold only around f195–196.
  - For f196–199 the last strand barely moves: it crosses the bottom at about 0.36–0.37 W and the top at about 0.76–0.78 W in all four frames.
- **INFERRED:**
  - Strands are not removed in order of distance from the gold strand, and the whole wall is also faded.
  - The cut at f199/200 lands on a line that is standing still, not one "still drifting outward".
  - The gold thread from f105 to the middle piece is lost.
- **Smallest test:** For f185–199, record each strand's x-position at mid-height per frame. Check that the outermost go first and that the gold strand's ID matches the last strand left.

### 5. f104–121: the gold strand appears instead of running, and the sweep is uneven (weakens / polish)
- **OBSERVED:**
  - The gold strand is absent at f104 and already full length (from the mark's lower-left edge to the frame bottom) at f105.
  - It is alone for f105–109, about 0.2 s.
  - Red strands fill the left side and underneath first (f110–116). Orange on the right starts around f116–117. Both sides are complete around f121.
- **INFERRED:**
  - "Runs toward the camera" is replaced by a one-frame appearance.
  - The left side leads the right by about 6 frames, so the two sides do not finish together.
- **Smallest test:** Measure strand length at full resolution for f104–107. Count strands per side per frame for f109–122.

### 6. f73–120: the push barely shows, then rushes (weakens; real-time check needed)
- **OBSERVED:**
  - The mark grows from about 0.27 W (f73) to 0.30 W (f99) and 0.34 W (f120), then to about 0.6 W by f132.
  - Frame change is about 0 across f60–100.
  - The cut's white clears from the centre outward in about 3 frames (f102–105).
- **INFERRED:** The ease-in is so steep that about 2 s of the push may read as a hold, followed by a rush. "Accelerating" is the intent; the question is whether the start of the push is visible at all.
- **Smallest test:** Plot mark width per frame for f70–135 and look for a sharp bend near f118 rather than a smooth curve.

### 7. f13–28: the cut opens in one step and the lower cut is nearly simultaneous (weakens / polish)
- **OBSERVED:**
  - The hairline grows slowly from the spark (f13–25, 12 frames).
  - f25 to f26 goes from a line to an open wedge, and the V is complete by f28.
  - The lower cut shows as a dot at f27 and full length at f28, 1–2 frames after the V opens.
  - f19 has a pink/magenta cast on the hairline that f18 and f20 do not have.
  - The V then holds with only its glow fading (f37–45) until the face sweep starts at f46.
- **INFERRED:**
  - "Widens from the hairline" happens in about one frame and may read as a pop.
  - The second cut is too close to read as "a moment later".
  - f19 is a one-frame colour flicker.
- **Smallest test:** Measure white-pixel area per frame for f24–30, and sample the hairline's RGB at f18–20.

### 8. f199–231: middle piece and side pieces are built in jumps and fragments (weakens)
- **OBSERVED:**
  - f199 is a thin line; f200 is already about a third to half of the middle piece's width; it is full by about f204. Most of the widening happens in the single step from f199 to f200.
  - Pan speed spikes for f196–210 and frames f203 and f205 are flagged.
  - The red "beams" (f210–224) and orange "beams" (f214–224) read as scattered short dashes over a wide diagonal band reaching the lower-left corner (f217–220), not as continuous beams.
  - The pieces land with comb-like ragged edges that stick out past the mark's outline (f225–231; clear in contact f229). They are clean by f232.
  - The mark shrinks quickly for f205–225, then much more slowly from about f226.
- **INFERRED:**
  - The widening starts near half width instead of from the strand.
  - The beams are broken into segments.
  - The pull-back may slow sharply as the pieces land.
- **Smallest test:** Measure the middle piece's width per frame for f198–206, and the mark's bounding box per frame for f200–260.

### 9. f246–300: cut lighting and glint (polish; full-resolution check needed)
- **OBSERVED:**
  - At f246–247 the mark reads as a red/orange M with no white cut.
  - The V lights edge first: thin outline at f248, grey fill at f249, white at f250.
  - The glint (f287–291) is a bright spot at the top-left of the V that appears to sit on or above the mark's top edge (f288–289).
  - A glint along the lower cut cannot be seen at strip scale.
- **INFERRED:** The glint may spill outside the mark. The measured PLAN-GLINT-SPILL fail is consistent with this.
- **Smallest test:** At full resolution for f286–300, mask out the mark's shape and measure any light outside it.

### 10. f292–330: the lock-up is motionless for about 1.6 s (Director's call)
- **OBSERVED:** Frame change is about 0 and f301–330 look identical.
- **INFERRED:** This is probably the MEDIA-FREEZE fail. The intent does not mention a rest. Whether it reads as a deliberate hold or a freeze can only be judged at normal speed.

### 11. f331–352: the exit is compressed and its steps overlap (weakens)
- **OBSERVED:**
  - The faces start wiping at f331 (upper-right corner of the orange piece). The letters start going out at f332, with the S of STUDIOS first, which is the correct reverse order.
  - All 12 letters and both faces are gone by f338–339, in about 8 frames. Arrival took about 25 frames for the letters (f253–277) and about 27 for the face sweep (f46–72).
  - A detached orange sliver sits at the upper right at f337.
  - The lower cut goes out f339–341. The V closes to a hairline f341–345. The hairline runs down-left into the point f345–348 without growing.
  - The spark plays f349–352 with its peak at f350, then black f353–360.
  - On screen, the final spark is at about (0.44 W, 0.47 H); the opening spark was at about (0.44 W, 0.57 H). It is the same point on the mark, but the lock-up sits higher in frame.
- **INFERRED:** The exit runs about 3x faster than the arrival, and the letters and faces go out at the same time. "One by one" and "the way they came" may not read.
- **Smallest test:** Count visible letters per frame for f330–340, then watch at normal speed.

## Against the stated intent
**Shown:**
- Dark head (f1–12) and spark (f13).
- Faces sweep left to right (f46–72).
- The cut becomes a dark window with a thin edge (f102–105).
- Gold strand leaves from the lower-left of the mark (f105).
- Strand colour follows direction (red left, orange right).
- Faces fade and reveal the strands (f131–138, about 0.33 s against the intended "about half a second").
- Strands become parallel (f164–168) with colours sorted across the frame (f169–186).
- The last few strands go out one at a time (f193–196).
- Single strand runs edge to edge (f196–199).
- Cut to the middle piece of light with a glow (f200–204).
- Camera is already pulling back after the cut.
- Middle piece turns to colour from bottom to top (f241–247).
- The cut lights edge first (f248–250).
- Letters arrive one by one, with STUDIOS overlapping MICAF (f253–277).
- Letters leave in reverse order.
- The closing steps (lower cut out, V to hairline, into the point, spark, black) run in the stated order.

**Partly shown:**
- Hairline widening: a one-frame snap at f26.
- Second cut "a moment later": 1–2 frames, nearly simultaneous.
- Accelerating push: hardly visible before about f115.
- Gold strand "runs": it appears instead.
- Both sides finishing together: the left side leads.
- Point drifts down through the centre, then out: it starts low, rises, then crosses.
- Roll "quickly at first and slowing, to a slant": no clear slowing.
- Beams build the side pieces: they read as fragments.

**Not shown:**
- Motion that never pauses (stall at f141–147).
- Strands clearing from the outer edges inward toward an identifiable gold strand.
- The last strand "still drifting outward as the cut lands".

## Must be checked at normal speed (strips cannot show these)
- Strobing and perceived speed in f148–194.
- Whether f141–147 reads as a stall.
- Whether the push reads before f115.
- Whether the f26 opening reads as a tear or a pop.
- The gap between the V and the lower cut.
- Pulses running along the strands toward the camera.
- The glint along the lower cut.
- Whether the exit is readable.
- Whether the lock-up hold reads as a rest or a freeze.
- Sound (not assessable here).

## Most important single problem
After the camera passes through the dissolving mark, the picture nearly stops for about six frames (f141–147), then jolts at f148 into a turn and roll that runs off the speed chart until about f194. The central move reads as push, stop, whip, not one continuous pass into the strands.
