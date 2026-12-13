<!-- zero-context critic 6 (agent ab042bdab210aecc9) on v10 render 5, given only CRITIC_BRIEF.md and its images; report saved verbatim below. Critic notes are evidence, never approval. -->

MICAF ident 01, blocking v10 (320x180): zero-context critic report

I read only CRITIC_BRIEF.md, strips/strip_01..04.png, onion.png, motion.png and contact.png in /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v10/review/.

**Limits of what I could see**
- In the strips each frame is about 160x90 px. Contact.png shows 12 frames at 320x180.
- So I cannot judge 1-px pops, sharpness changes or thin-edge colour from these images. Where that matters I say so.
- I worked frame numbers out of motion.png from the plot axis (f1 at the left edge of the box, f360 at the right). They are good to about ±1 frame.
- onion.png is mostly covered by the black last frames and the end lock-up. It told me almost nothing about arcs or spacing.

---

## 1. f100–140: the mark turning into lines

**OBSERVED**
- **f97–f102:** The V and the slashes are solid white. A soft white halo sits above the mark's top edge.
- **f103:** A dark area first appears inside the V. The halo above the mark is weaker.
- **f103 → f104:** This is the clearest single step in the passage.
  - At f104 the dark area inside the V is much larger and has a rounded shape, like a blot with a white rim. It does not follow the V's straight sides.
  - The halo above the mark is gone at f104.
  - f105 shows the same rounded dark shape, a little larger.
- **f106–f107:** The opening becomes V-shaped, with a thin white rim. So the white clears in about 4–5 frames (f103–f107, about 0.2 s).
- **The cut after the clearing:** From f109 on, the V and slash openings are plain black (background). For the rest of the passage the mark reads as a notched "M" with black gaps.
- **f107–f108:** A thin line appears inside the mark where the slashes run. Next to it are thin reddish lines, which are the cut's former edges.
- **Gold line running out:**
  - f109–f112: the gold line extends past the mark's top and bottom.
  - f113–f114: it reaches the bottom edge, then the top edge.
  - f115: it runs fully edge to edge. So the run-out takes about 7–8 frames (f108–f115).
- **Thin red edges:** These are visible beside the gold line at f109–f113 and gone by about f115. That matches "take on red and orange and fade".
- **Gold line alone:** It stands alone, with the mark still solid, for about f115–f120 (6 frames, 0.25 s).
- **f115–f140:** I see no jump, pop or flicker between consecutive frames at strip resolution.
- **motion.png:** There is only a small bump in frame-to-frame change around f102–f108. Nothing there is spike-sized, and luma falls smoothly from about f110 to f132.

**INFERRED**
- The clearing seems to be driven by a radial (distance-from-a-point) mask, not by distance from the cut's centre line. That would explain the round blot at f104–f105.
- The halo seems to go out together with the white fill, so the glow outside the mark dies within about 2 frames (f102–f104) and may read as a small dip at speed.

**Needs full resolution or normal speed**
- Whether f103→f104 reads as a pop.
- Any change of sharpness in the gold line as it narrows out (f106–f109). These thumbnails cannot show it.

**Smallest test:**
- View f102–f108 at 320 px, scaled up 4x with nearest-neighbour.
- Make a difference image of f103 against f104 to see whether the clearing front is V-shaped or round, and whether the halo outside the mark drops in one frame.

## 2. f115–160: does the mark become its own strands?

**OBSERVED**
- **f121–f135, within the mark's outline:** Solid colour gives way to thin stripes of the same colour with black between them.
  - Red stripes stay in the red area and orange stripes in the orange area.
  - The V notch and the slash openings stay black gaps (clearest in contact f132).
  - In the strips this reads as the faces turning into strands, not as a pattern laid over them.
- **Direction and order:** The change starts next to the gold line.
  - The orange side, to the right of the line, is striped first (f122–f125).
  - The red side starts around f125–f126.
  - The far top-left corner of the red piece is still solid at f132 (contact f132 shows a solid red cap at its top-left). So it does go band by band outward, and the right side finishes earlier because the line sits in the right part of the mark.
- **Fully striped mark:** The mark, with its gaps, is fully striped and still inside its outline only for about f131–f136 (about 5 frames, 0.2 s).
- **f137 onward:** The stripes grow along their length past the outline.
  - f137–f144: the striped area becomes a slanted, stepped, ragged-edged band along the gold line.
  - f145–f152: it widens into a parallelogram. The top-left and bottom-right corners fill last.
  - f153: the frame is full.
- **Pauses:** There is no stall between f115 and f160. The two moments the intent wants the viewer to read are each 5–6 frames long:
  - the gold line alone (f115–f120)
  - the mark drawn in stripes (f131–f136)
- **Wall colour:** At f164 (contact) all strands left of the gold line are one red and all strands right of it are one orange. There is a hard two-colour split at the gold line, with no step through vermilion.

**INFERRED**
- At 24 fps, 5–6 frame states are likely to pass before the eye takes in "the mark drawn in stripes". The likely risk is that at speed it reads as a quick turn into a stripe pattern rather than "the mark is its own strands". This must be checked at normal speed; the strips cannot settle it.

## 3. f140–198: wall evenness, sliding, gathering, same line

**OBSERVED**
- **Strand spacing and slant:** At contact f164 and in strip rows f153–f180 the strands look evenly spaced and parallel.
  - The red strands on the left look thinner and darker than the orange ones on the right, so the two halves carry different visual weight.
- **Slant of the gold line (uncertain):**
  - In contact f164 the gold line looks steeper than in contact f132 and f197. My estimate is about 28° from vertical against about 35°.
  - My strip-level readings of f164 do not confirm this.
  - So I cannot say the slant is constant, and I cannot say it changes. It needs measuring.
- **Sideways motion:**
  - motion.png: the global pan speed is flat at zero from f13 to f198.
  - In the strips the gold line stays in the same screen place from f115 to f199. It runs from about x 54–60 at the bottom to about x 118–123 at the top of each 160 px cell. Any drift is within my reading error of about ±5 px at 320.
- **The wall at rest (f153–f180):** It looks static in the strips. The stripe count and spacing do not visibly change, so I cannot see the push-in. I also cannot see the "faint pulses".
  - motion.png still shows a non-zero frame-to-frame change across f155–f185. Something is moving that the strips cannot show.
- **Gathering (f181–f192):**
  - Strands go out from the outer edges toward the gold line. The edge of the black is parallel to the strands.
  - Many go at first (f182–f186), then a few per frame (f187–f191). Only the gold line is left at f192.
  - Black opens on the left side first (f183–f185), while strands still reach toward the right edge until about f186–f187.
  - At f191 one red strand is still beside the gold line on its left, with no matching orange strand on the right.
  - So it does not look "both sides alike" at the end. I am moderately confident of this at thumbnail size.
- **Same line through the cut:** At strip resolution, f192–f199 is the same thin line in the same place.
  - I see no visible brightening of the line in f192–f198.
  - Mean luma is at its lowest of the middle section here (about 0.02).

**INFERRED**
- The left/right difference may come from the gold line sitting right of frame centre while both sides lose strands at the same rate. In that case it is geometry, not a timing fault, but on screen it still reads as uneven.
- If the slant really does change around f164, a camera roll or a tilted plane under the push-in would explain it. This is unverified.
- A periodic stripe wall can slide by a whole number of stripe spacings without the stills, or a pixel-based pan estimator, showing it. The fixed gold line makes a large slide unlikely, but "nothing slides" must be checked at speed.

**Smallest test:**
- Fit a line to the brightest cream pixels in every frame from f107 to f199, and plot angle and offset per frame.
- Find the strand angle at f150–f180 (for example with an FFT of the stripe pattern).
- Count strands on each side of the gold line per frame across f181–f192.
- Sample the hue along one horizontal line at f164.

## 4. The cut f198 → f199 and the rest of the piece

**OBSERVED**

**The cut**
- **f198 → f199:** No visible break. The line is identical in place and thickness at strip resolution.
- **f199 → f200 (the break comes here):**
  - At f200 the line has already become a wide, bright cream slab, many pixels wide, in its upper part.
  - It reaches full width by about f202–f204 and is cropped by the top edge.
  - The motion.png peaks all sit around f199–f202:
    - the largest frame-to-frame change in the film (0.039, top of scale)
    - a pan spike to the top of the scale (106 %W/s)
    - a luma jump to the brightest point of the film (0.148 at about f205)
- **f200–f206:** The lower part of the gold line stays as a thin tail running to the bottom-left edge below the slab. It goes out about f206–f207, so the line looks split rather than widened.

**Pull-back and build**
- **f203–f232:**
  - The camera pulls back and the slab moves from upper right to centre.
  - Pan speed shows a saw-tooth jitter of about 5–15 %W/s, changing direction frame to frame.
- **f211–f224, "beams":**
  - Red ones rise from the lower left and orange ones come down from the upper right.
  - In the strips they read as scattered short dashes or scratches, like rain or debris, not as beams of light that build a solid piece.
- **f225–f240:**
  - The red and orange pieces have streaky, scratched texture, and streaks stick out beyond the outline. The red piece's top-left and the orange piece's lower-right are very clear in contact f229.
  - The edges look clean from about f241.

**Keystone colour and cut lighting**
- **f241–f247:** The keystone changes from cream to colour.
  - At f246–f247 the cut is not lit, so the mark briefly reads as a solid "M" with a black V notch.
- **f248–f250:** The cut lights white.
  - f248: white edges first.
  - f249: the V is filled mid-grey for one frame.
  - f250: white.
  - Pan kick at about f247 (about 30 %W/s), matching the VID-PAN-KICK warning.

**Letters and glint**
- **f253–f276:** The letters light one by one. STUDIOS starts at about f256 while MICAF is still arriving, as intended.
- **f288–f295:** A soft pale glint at the top-left of the V. In contact f295 it seems to sit on or just over the mark's top edge, so spill outside the mark is possible.
- **Glint along the lower cut:** I cannot find it in the thumbnails.

**Exit**
- **f331–f339:**
  - The faces wipe away (the orange first, from the top-right, then the red) while the letters go out, all in about 8–9 frames.
  - Arrival took about 23 frames for the letters and about 16 or more for the faces.
  - So letters and faces leave at the same time, about 2–3 times faster than they came, not in the intent's order.
- **f336–f337:** Small leftover flakes of orange (top-right of the V) and red (left) remain for 1–2 frames.
- **Rest of the exit:**
  - f340–f341: the lower cut goes.
  - f341–f345: the V closes to a hairline.
  - f345–f348: the hairline shrinks toward the lower left.
  - Pan reads the top of the scale at about f343–f349.
  - f349–f352: a spark flares (strongest at f350) and fades. It is at about the spot where the spark began at f13, within my reading error.
  - f353–f360: 8 black frames.

**Earlier in the piece**
- **Opening, f13–f25:** The hairline grows in length from a dot.
  - f19: the hairline's glow is pinkish for one frame, unlike f18 and f20.
  - f25 → f26: the line becomes a filled white wedge in a single frame, so the "widening" is close to a jump.
- **Push-in in act 1:** The mark's width at 320 px is about 68 (f66), 94 (f99) and 120 (f132). That is equal steps, so on screen the push does not read as accelerating.

**INFERRED**
- The f199→f200 jump looks like the slab's width animation starting at a large value, or with no ease-in, at the start of the new shot.
- The visible effect is a pop, plus a large flash in the brightest frames of the film. Whether that reads as a deliberate "hit" or a cheap flash must be judged at normal speed.
- The f211–f240 texture looks like many separate short streak elements whose leftovers are not clipped to the piece outlines.
- The f203–f232 pan jitter could be estimator noise from the streaks during a scale change, or real strobing of fast dashes without motion blur. Only normal-speed viewing settles it.

**Smallest test:**
- Measure the slab width per frame across f199–f206.
- Make masks of pixels outside the final mark outline per frame across f220–f245.
- Do phase correlation limited to the keystone area across f203–f232.

## 5. Ranked problems (most important first)

1. **f211–f240, the beam build (blocks):** The pieces are built from scattered short dashes and then sit for about 15 frames with scratchy, streaked edges and streaks outside the outline (contact f229). This happens just as the mark should look most precise. It is the one passage that looks cheap rather than unfinished, and "precision" is the first feeling the intent asks for.
2. **f199→f206, the widening (blocks or weakens; confirm at speed):** The match cut itself holds at f198/f199. Then the hairline turns into a wide slab within one frame (f200), leaves a thin tail below it until about f206, and flashes the film to its peak brightness. This is the largest frame-to-frame change and pan spike in the piece. It reads as a jump, not "widens".
3. **f115–f192, the transformation's readability and symmetry (weakens):**
   - The two states the viewer must read are only 5–6 frames each: the gold line alone (f115–f120) and the mark drawn in stripes (f131–f136).
   - The wall is a hard red/orange split at the gold line, not red through vermilion to orange.
   - The gathering is not visibly "both sides alike": black opens on the left first and a lone red strand remains at f191.
   - The clearing at f103–f105 makes a rounded blot rather than following the V.
   - The gold line's slant at f164 needs measuring.

**Most important single problem:** From f211 to f240 the left and right pieces form from scattered dashes and keep scratchy, streaked edges that spill past the mark's outline, so the mark arrives looking dirty instead of precise.

**Must be checked at normal speed (the strips cannot show these):**
- whether f103→f104 and f199→f200 read as pops or as intended hits
- whether f115–f136 is readable at 24 fps
- the push-in and the pulses on the wall (f153–f180)
- strobing of the beams (f203–f232)
- how rushed the exit feels (f331–f348)
- sound