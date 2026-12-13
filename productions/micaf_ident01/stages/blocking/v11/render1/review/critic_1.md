# Critic 7 (zero-context), blocking v11 render 1, 3 Dec 2026
Saved verbatim. It read only `CRITIC_BRIEF.md` and the images it points to. Its notes are evidence, not approval;
recorded with `gate.py record-critic`. My measurements of its claims are in `critic_checks.md`.

---

## Critic report: MICAF ident 01, blocking v11 (320x180, 408 frames)

**What I read:** `/Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v11/review/` CRITIC_BRIEF.md, strips/strip_01 to strip_05.png, contact.png, motion.png and onion.png. I opened nothing else.

**What the strips can show:** each strip thumbnail is about 160x90, half the size of the proof. At that size one strand is about 1 px wide, so a strand that flickers, doubles or shows a seam for one frame can hide. Where that matters I say so and name a full-size check. onion.png is mostly covered by the lock-up and the strand overlay, so it gave me no frame-specific evidence.

---

### 1. f100–153: the mark turns into strands and unfolds into a wall

**OBSERVED**
- **f97–102:** the V is solid white, with a halo spilling above the mark's top edge.
- **f103–106:** the white V empties from its centre. A black hole shows at f103–104, and by f105–106 the V is black with a white rim.
- **f107–108:** the rim is thin. A short gold line first appears inside the mark along the slant of the slash. I can first see it at f107, not f104.
- **f108→f109:** the white rim on the V goes in a single step. From f109 the V is a black notch. Two bright red/orange bars lie along the slash edges (clearest in contact f112) and fade by about f116.
- **f109–116:** the gold line grows out of the mark. It reaches the top edge at about f114 and the bottom at about f116. It grows evenly, with no jump.
- **f116–120:** the gold line runs edge to edge, alone over the still-solid mark, for 5 frames (about 0.2 s).
- **f121–132:** strands form first next to the gold line, in the orange/vermilion area (f121–126). The far-left red area turns to strands last (f127–132). Because the line is right of the mark's centre, this matches spreading outward from the line.
- **f133–136:** the whole mark is drawn in stripes, with the V showing as a black gap, for 4 frames (about 0.17 s).
- **f137–151:** strands grow along the slant past the mark's outline. The wall is a diagonal band, and the black triangles top-left and bottom-right shrink until the corners fill at about f151–152. The growth gets larger each frame. I see no stall and no reversal.
- **Spacing:** strands look evenly spaced inside the mark and across the wall at this scale.
- **f151→f152 (and a mirror at f216→f217):** in the thumbnails the strand texture changes character.
  - f145–151 look coarse and bright, and the gold stands out.
  - f152–156 look finer and darker, and the gold is hard to pick out. From f157 the gold is clear again.
  - The same change happens in reverse: f212–216 look fine and dark, then f217 looks coarse and bright again.
  - Mean brightness in motion.png has no dip at either point.

**INFERRED**
- The f152–156 and f212–216 look is probably a thumbnail moiré as the strands leave and return to their rest slant. It sits evenly either side of the upright moment, and brightness does not dip. But these are exactly the frames where the brief asks about a "change of sharpness", so I cannot clear them from the strips.
  - **Test:** step through f149–158 and f210–219 at full 320x180, or at 2x nearest-neighbour.
- The rim vanishing at f108→f109 may read as a small pop.
  - **Test:** flip between f108 and f109 at full size.

**Against intent:** the order is right: the V empties, a gold line runs out to both edges and is alone, stripes spread from the line with the V as a gap, and the wall unfolds to full frame. Two "moments" are very short: the gold alone (about 5 frames) and the mark in stripes (about 4 frames). Whether they register needs real-time viewing.

The brief's QC list includes a PLAN-COMB-SEAM failure. I cannot see a seam at the mark's old outline at strip scale; check f137–151 at full size.

**Severity:** polish, unless the full-size check shows the f151/152 change is real, in which case it weakens.

---

### 2. f150–226: the wall turns to vertical and back

**OBSERVED**
- **Timeline:**
  - The lean reduces from about f152 to f180.
  - The strands are upright from f181 to f193.
  - They lean back from about f194 and reach the rest slant by about f217.
  - The wall holds slanted f217–227, and the gather starts at f228.
- **Rigid wall:** in every thumbnail the strands stay parallel and evenly spaced. The gold strand stays among them near the centre. In the contact sheet, the gold's mid-point sits at about 55% of frame width at f149, 54% at f186 and 57% at f223, so the pivot stays put. Upright frames f181–192 hold the gold at the same x.
- **Defects:** I see no dark corners anywhere in f152–227. At this scale I see no missing, doubled or jumping strand.
- **motion.png:**
  - Frame-to-frame change sits at the chart's ceiling for about f156–180 and f195–219. Both windows are hatched red.
  - Between them it drops to near zero, about f183–191.
  - It climbs from about 0.03 to the ceiling within about 3 frames (f154–156) and falls back within about 3 frames (f217–220).
  - Global pan speed goes off the scale in exactly the same two windows (the QC warns VID-PAN-SPEED and VID-PAN-KICK).
- **Durations:** about 24–29 frames down, 12–13 upright, and 24–26 back. The two halves are near-mirror images.

**INFERRED**
- With fine strands, the frame-change measure saturates, so it cannot show the speed curve inside the turn. Its steep edges do suggest the turn reaches full speed within about 3 frames and stops within about 3. That ease may be too short for "smoothly and at an even pace".
- **Risk of strobing at the corners.** My estimates from the contact sheet:
  - Strand spacing at f186 is about 10 px at 320 wide.
  - The turn is about 35° over about 25 frames, which averages about 1.4° per frame.
  - Mid-turn, a point near a frame corner is about 130 px along its strand from the pivot. It moves about 3 px per frame on average and about 5–6 px at peak, which is about half the spacing.
  - At half the spacing or more, evenly spaced strands without motion blur lose a readable direction. The corners could shimmer or appear to run backwards.
  - The pan tracker failing in exactly these windows fits that reading.
  - Stills cannot show this. Check at normal speed, watching the four corners, and again in the motion-blur proof.
- **Strands may seem to slide inward.** In a true rotation, strands at mid-height move toward the gold as they stand up, because horizontal spacing shrinks from about d/sin 55° to d. My counts agree: more strands cross the frame at f186 than at f223. That is geometrically correct, but at speed it could read as a squeeze rather than a turn. Check at normal speed.
- **The upright moment:** at about 0.5 s it is long enough to register. But change drops to near zero for about 8 frames, and the pulses are not visible in stills. It may read as a freeze rather than a rest; this needs real-time viewing.
  - The QC's MEDIA-FREEZE failure could point at this window, but I cannot see which window it flagged.

**Against intent:** the strips show the wall turning about the gold strand, staying parallel, with no corners, and with colour staying in place. Stills cannot show "smoothly, at an even pace" or "faint pulses travel along the strands", and I see no pulses.

**Severity:** unverified. It could block if strobing shows at normal speed.

---

### 3. Wall colour, f150–226

**OBSERVED**
- In every frame the left of the frame is red and the right is orange, whether the strands are slanted or upright. The colour stays where it is while the strands turn.
- At f186 (contact sheet) each upright strand reads as one colour along its length, as intended.
- The field reads as two groups rather than an even sweep:
  - About the left 40% is a fairly uniform red.
  - The shift to orange happens around the gold and just right of it.
  - The right third is light orange.
- At f186 and f223 the strands at the left edge are not visibly deeper than the red at centre-left.
- At f149 the leftmost strands look darker, but those are the newest strands of the unfolding.
- I see no hard band edges at this scale.

**INFERRED**
- The red end of the gradient seems to hold flat across the left of the frame, and vermilion is squeezed into a narrow middle. The result reads as "red half and orange half", not deep red through vermilion to orange.
- The QC's PLAN-SPECTRUM-COVER failure fits this, but I cannot verify the measurement.
  - **Test:** sample strand colour at 10 evenly spaced x positions in f186 and plot the hue.
- The left edge looks darker at f149 than at f223.
  - **Test:** compare the leftmost strand's colour in those two frames at full size.

**Severity:** weakens.

---

### 4. The gather, f222–247, and the gold line's continuity

**OBSERVED**
- **f228:** the first black corner opens, top-left. By f229–230 black shows both top-left and bottom-right.
- **f229–232:** many strands go per frame. **f233–238:** one or two go per frame. So "many at first, fewer each frame" is there.
- **The end is not alike on both sides:**
  - **f236–238:** the last strands beside the gold are red and lie to its left.
  - From about f235 I see no orange strand to its right.
  - f237 shows about 2 red strands plus the gold; f238 shows 1 red plus the gold.
  - f239 is the gold alone.
- **f239–247:** the gold is alone for 9 frames. Mean brightness rises slightly over f237–246, which fits "brightening", but the thumbnails cannot show it.
- **Gold line continuity:** a gold line is present in every frame from f107 to f247 and never vanishes. Its slant at f116–136 and at f239–247 matches within what the thumbnails resolve, and it drifts only slightly with the push-in. It is hard to pick out in f152–156 and f212–216 (see section 1).
- **Low confidence:** at f239–240 the line looks slightly longer and shallower than at f241–247.

**INFERRED**
- The right (orange) side seems to empty 2–3 frames before the left. A likely cause: the gold is off-centre in the wall, since the frame's top-left corner is farther from it than the bottom-right. If the same number of strands goes from each side per frame, the left side runs out later.
  - **Test:** count the strands on each side of the gold in every frame f228–239 at full size.
- **Test for the line being one line:** overlay f120, f186, f223, f240, f241 and f246 at full size and compare angle and mid-point. This would also settle the possible f240/f241 change.

**Severity:** weakens.

---

### 5. The cut f246→f247 and the rest of the piece

**OBSERVED**

*The cut and the keystone*
- **f246 and f247:** identical at strip scale, with the same thin line in the same place at the same angle. The cut itself is invisible.
- **f247→f248:** in a single frame the line becomes a broad, pale cream keystone, roughly a quarter to a third of its final width.
  - It reaches full width at about f251–252, and its top is cropped by the frame edge over f248–252.
  - Mean brightness jumps from about 0.015–0.02 to 0.148 (the top of the chart) over about f247–251. This is the biggest exposure change in the film.
  - Frame-to-frame change spikes to about 0.04 at f247–248.
- **f248–253:** a thin piece of the gold line stays below the keystone as a separate tail, then shrinks away.

*Pull-back and build*
- **f253–289:** the camera pulls back. The keystone shrinks into frame and the mark reaches lock-up size at about f289. In f250–285 the pan-speed trace is jagged and up-and-down rather than a smooth curve.
- **f259–272:** the red beams from the lower left and orange beams from the upper right are scattered short rectangles of different sizes, many off their line of travel. They read as debris rather than beams of light.
- **f273 to about f284:** the red left piece's upper-left edge stays ragged and streaky, then turns solid.
- **f289–295:** the keystone turns from cream to orange, bottom to top, as intended.

*Lock-up*
- **f296–298:** the V lights edge first, but at f297 (contact sheet) its fill is a flat mid-grey, not light.
- **f301–325:** the letters light one by one, and STUDIOS starts at f305 while MICAF is still arriving, as intended. The lock-up composition over f326–378 is centred and clean.
- **f335–341:** a glint sits at the V's top-left. Contact f334 shows a reddish glow outside the mark's top edge. I cannot see the lower-cut glint at strip scale.

*Outro*
- **f379–387:** the letters go out in roughly reverse order: about 8 frames for 12 letters, against about 24 frames to arrive.
- **f381–387:** the faces go out from the cut's diagonal toward the lower left and upper right in about 6 frames.
- **f388:** the lower cut is gone. **f389–393:** the V closes to a hairline. **f393–397:** the hairline shortens toward the lower left without growing.
- **f397:** a point. **f398:** a flare. **f399–400:** it fades. **f401–408:** 8 black frames.
- The end point lands near the opening spark's screen position (f13), perhaps slightly higher. Overlay f13 and f397 to check.

*Opening (for completeness)*
- f1–12 are black.
- At f19 the spark has a magenta tint unlike the frames either side.
- **f25→f26:** the hairline becomes a wide white V wedge in one frame.
- f27–31: the lower cut strikes.
- f46–72: the faces sweep in from left to right.
- f73–120: the push is visible and speeding up: the mark's width grows about 2, then 3, then 5 thumbnail px over successive stretches.

**INFERRED**
- **f248:** a widening that starts at a quarter to a third of full width, with a jump in brightness of seven to ten times, will probably read as a flash-pop rather than "the strand widens". The leftover tail makes the keystone look like a new object laid over the line.
  - The QC fails CAM-EASE-ENDS-START for the second camera, which suggests it starts at full speed on the same frame. That adds a third change to the same moment.
  - Check at normal speed. **Test:** measure the keystone width per frame over f246–254.
- **f259–272:** the scattered beams read as particle debris, which may look cheap in a professional ident. Weakens.
- **f297:** the grey V is probably an opacity fade on the fill. It reads as grey, not as light. Polish to weakens.
- **f335–341:** the glint spills outside the mark, which fits the QC's PLAN-GLINT-SPILL failure. Polish.
- **Outro:** it is compressed: departure takes about a third of the arrival time, and the face wipe takes about 6 frames. Whether "one by one" reads needs real-time viewing.
- **f25→f26** and **f19:** a one-frame opening of the cut and a one-frame colour flicker. Polish; check at speed.

---

### 6. Ranked problems

1. **f247→f248, the strand becomes the keystone** (blocks or weakens; confirm at speed). The cut at f246/247 is invisible. One frame later the hairline is replaced by a quarter-to-third-width keystone, brightness jumps seven to ten times over about 4 frames, and a leftover gold tail hangs below until about f253. It reads as a pop, not a widening.
2. **f235–238, the gather ends on one side** (weakens). The orange side empties first, and red strands linger left of the gold for 2–3 frames, against "both sides alike".
3. **f152–219, the turn cannot be cleared from stills** (unverified; could block).
   - The frame-change measure is saturated and the pan tracker goes off-scale in both halves.
   - The estimated corner movement at peak is about half the strand spacing, with no motion blur, so strobing or backward-looking strands are likely at the corners.
   - The texture changes at f151/152 and f216/217 in the thumbnails.
   - The upright rest (f183–191, near-zero change) may read as a freeze.

Next in line: debris-like beams (f259–272) and the ragged red piece (f273–284); the colour reading as two halves rather than an even sweep (f150–226); the grey V (f297); the glint spilling outside the mark (f335–341); and the rushed outro (f379–387).

**Needs real-time viewing (stills cannot show it):**
- how smooth the turn is and whether its pace reads
- strobing at the corners
- whether the upright moment feels like a rest or a freeze
- the pulses along the strands
- whether the two short moments (f116–120 and f133–136) register
- how hard the f248 flash is
- the outro's pace
- all sound

### Most important single problem
At f247→f248 the gold line doesn't widen: in one frame it is replaced by a broad, much brighter keystone, with a leftover tail of the line below it until about f253, so the move the whole middle section builds toward reads as a pop.
