# Critic 2 (zero-context-critic, read strips last to first), blocking v06

MICAF ident 01, Direction A "Light in the cut": zero-context critique of blocking v06 (320x180)

**What I read:** CRITIC_BRIEF.md, then strips/strip_04 → 03 → 02 → 01, then all four strips again, then motion.png, onion.png and contact.png. The files are in /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v06/review/. I opened nothing else.

**Limits:**
- The strip thumbnails are about 160x90 px, so every angle and size below is approximate (plus or minus 1–2 thumbnail px).
- I cannot play video. Anything about speed, snap, how a hold feels, or sound must be checked in review.mp4 at normal speed. I list those items at the end.

---

## 1. Observed, issue by issue (frame numbers from the strip labels)

### Issue A: The fly-through into the strands hitches and reverses (f141–163)

**Severity:** blocks, if the f145 stall is confirmed at speed. The reversal of the point weakens.

**OBSERVED**
- **f137–141:** The faces are still flat red (left) and orange (right) colour fields filling the frame, with strands drawn over them.
- **f141 → f142:** Within about one frame the flat fills are gone. Separate strands and a dark V-shaped hole at top centre take their place. The fill does not fade over several frames.
- **f143–144:** Thin white lines (the cut's lit edges) run from the frame corners to a point at bottom centre.
- **f145 and f146 are almost identical.** In motion.png the frame-to-frame change curve drops to about 0 at x≈398, which is about f145. That dip sits inside the highest-change section of the film (about 0.1 before, 0.229 just after).
- **f145–163, path of the point where the burst converges:**
  - f145–147: bottom centre, about (80, 88) in the thumbnail.
  - f148–151: rises.
  - f151–154: roughly stalls at about 60–65% of frame height.
  - f155–162: moves back down and to the right.
  - f163: leaves at the bottom-right corner.
  - onion.png agrees: the strands converge at the lower-right corner.

**Why it reads wrong:**
- This should be the fastest, most continuous move in the film, but it holds for one frame.
- The point does not "cross the frame". It enters at the bottom, climbs, stops, and goes back out near where it came in. That is a U-shaped path, and it will read as a bounce.

**INFERRED**
- f145 may be where camera A hands over to camera B. If camera B starts from rest, its eased start would remove the speed it should carry over from camera A. The measured fail on camera B (CAM-EASE-ENDS-START) fits that idea, but I cannot see which frames camera B covers.
- The faces vanishing at f141→f142 looks like the camera crossing the face plane (clipping), or a fade ramp that is only one or two frames long.

**Smallest tests**
- From the camera path data, plot camera speed (location and rotation) per frame for f135–155, and see whether it falls to 0 at the handover.
- Overlay f144/f145/f146 at 480x270.
- Track the strands' convergence point per frame for f142–165 (fit where the lines intersect) and plot its y position; a reversal will show plainly.
- Plot face opacity and camera-to-face-plane distance per frame for f125–145.

### Issue B: The turn and the roll happen one after the other, and the roll eases in instead of starting fast (f160–192)

**Severity:** weakens.

**OBSERVED**
Approximate dominant strand angle, measured from horizontal:

| Frames | Angle | Rate |
|---|---|---|
| f164 → f168 | about −20° → −3° | about 4.5°/frame |
| f168 → f172 | about −3° → +3° | about 1–1.5°/frame (nearly stopped at horizontal) |
| f172 → f180 | about +3° → +30° | about 3.5°/frame |
| f180 → f192 | about +30° → +40–45° | under 1°/frame |

So the angle changes fast, then slow, then fast, then slow.

**Why it reads wrong:**
- The intent asks for a roll "quickly at first and slowing".
- On screen, the first part (f164–168) is really the vanishing point leaving the frame (the turn). The roll itself starts at f171–172 and accelerates out of a near-standstill.
- The result is a dead spot at horizontal (f168–172) between two moves that do not overlap.

**INFERRED:** The turn and the bank/roll are keyed back to back, each with its own ease-out and ease-in, rather than overlapping.

**Smallest test:** Measure the dominant strand angle per frame for f160–195 (structure tensor or Hough) and plot angular velocity. The intent needs the peak at the start of the roll and no dip near 0°.

### Issue C: The strands do not go out cleanly, and the strand changes across the cut (f187–200)

**Severity:** weakens.

**OBSERVED**
- **f187–192:** The strands dim from the upper left. f191–192 are mostly black, with faint red strands only at the lower right.
- **f193:** Thin red, orange and gold strands are lit again across the whole diagonal. The part of the frame that had gone dark lights up again.
- **f194:** Fewer strands.
- **f195–196:** One gold strand from edge to edge at about 41°.
- **f197–199:** One gold strand at about 54°. The top end stays roughly where it was; the bottom end jumps right by about 35 thumbnail px (about 70 px at 320 wide). contact.png f197 confirms the steeper angle.
- **f197–199:** The strand is completely still; frame-to-frame change is near 0 at about f197.
- **f199 → f200:** The keystone appears already partly widened.
- **f200–205:** The keystone's long edges seem to rotate from about 60° to about 45° (uncertain at this size).

**Why it reads wrong:**
- Strands that had gone out come back on, which reads as a flicker or a pop.
- If f196→f197 is the intended "Cut", it is a cut from the same strand to the same strand at a slightly different angle and position. That reads as a jump or glitch, not as a deliberate cut or a clean match.

**INFERRED:**
- The orange marker at about f193 in motion.png may be the edit point. If so, the cut comes before the single strand is reached, which reverses the order in the intent.
- Mean luma is near 0 for about f194–199. That may be what triggers the MEDIA-BLACK and MEDIA-FREEZE fails in the beat windows (unverified).

**Smallest tests:**
- Count lit strands and mean luma per frame for f185–200; this should only ever decrease.
- Confirm the editorial cut frame.
- Overlay f192/f193 and f196/f197.
- Measure strand angle and midpoint on each side of the cut.

### Issue D: The mark is darker and duller in Act 1 than in the end lock-up (f46–112 vs f253–330)

**Severity:** weakens (brand colour continuity).

**OBSERVED:** In contact.png, at f66 and f99 the faces are dark crimson and a muted brown-orange. At f262, f295 and f327 the same faces are bright red going to bright orange. The strips show the same difference.

**Why it reads wrong:** It is the same mark, but it is not the same colour.

**INFERRED:** Act 1 uses a different exposure, lighting or material state. That may be the cause of the PLAN-FACE-SAT fail.

**Smallest test:** Sample the mean RGB/HSV of the left face and the right face at f90 and at f300.

### Issue E: The beams build the pieces as a scattered spray, leaving ragged edges (f210–240)

**Severity:** weakens.

**OBSERVED**
- **f210–224:**
  - The red elements come in from the lower left and the orange from the upper right. The directions are correct.
  - They read as many short, broken dashes scattered over a large area (down to the bottom-left corner), not as continuous beams laying down a piece.
  - They seem to arrive all together, not one after another.
- **f222–236:** The left piece's top edge is jagged and hatched. In contact f229, red and orange streaks stick out past the silhouette.
- **About f237–240:** The silhouette becomes clean.

**INFERRED:** The beams start at nearly the same time and their tails are short and too many. That may relate to the PLAN-BAR-ONEBYONE fail.

**Smallest test:** At 480x270, render every frame from f205 to f240 and list the frame on which each beam starts and lands.

### Issue F: The cut opens as a snap, and the lower cut is almost simultaneous (f13–33)

**Severity:** weakens; needs a real-time check.

**OBSERVED**
- **f1–12:** Black.
- **f13–18:** A spark, then a short line.
- **f19:** One frame with a pink/magenta glow, between white frames f18 and f20.
- **f20–25:** The hairline grows up and to the right.
- **f26:** It turns into a wedge.
- **f27:** The V is fully open.
- **f27:** A dot appears where the lower cut will be; f28–30 the lower slash grows.
- **f28–33:** Strong warm glow, peaking at f31–32.

**Why it may read wrong:**
- "The cut widens from the hairline" happens in about 2 frames, which may read as a pop rather than a tear.
- The lower cut follows the opening of the upper cut by about 1 frame, which is not "a moment later". This is consistent with the PLAN-CUT-LEAD fail.
- The f19 tint is a one-frame colour flicker (polish).

**Smallest test:**
- Frame of the first lower-cut pixel minus the frame where the upper cut reaches full width.
- Hue of the glow over f17–21.

### Issue G: The window phase brightens before it clears, then clears in about 3 frames (f97–108)

**Severity:** weakens.

**OBSERVED:**
- **f97–102:** A bright white bloom sits at the top centre of the V and spills above the top edge of the block (also visible in contact f99).
- **f103–105:** The V goes dark in about 3 frames, leaving thin white edges.

**Why it reads wrong:** The cut should clear from its centre outward. Instead the rim flares first, and then the centre empties almost at once.

**INFERRED:** Light from the rim or edge flares at that point in the push.

**Smallest test:** Per frame for f95–110, mean luma inside the V mask and in a band just outside it.

### Issue H: A halo flashes when the cut lights (f248–252)

**Severity:** polish/weakens.

**OBSERVED:**
- **f248:** The edges light first, which is correct.
- **f249–251:** A large soft white halo spreads well outside the mark.
- **f252:** The halo is gone.
- motion.png shows a global-pan spike at about f248, but the mark does not move between f247 and f249.

**INFERRED:** The bloom is a glow spill, and the pixel-based pan estimator reads it as a camera kick. It is probably part of the VID-PAN-KICK warning and the PLAN-GLINT-SPILL fail.

**Smallest test:** Luma outside the mark's silhouette per frame for f246–254.

### Issue I: The outro departs from the intro (f331–353)

**Severity:** weakens/polish.

**OBSERVED**
- **Faces (f331–337):** The right piece retreats to the upper right and the left piece to the lower left. A dark diagonal opens where the keystone was. This order is correct.
- **Type (f334–338):** STUDIOS and MICAF appear to dim all together rather than letter by letter. This is not certain at thumbnail size.
- **Lower cut (f338–340):** Goes out.
- **V (f341–344):** Narrows to a small wedge, about 15 thumbnail px.
- **f345:** A full-length hairline from the start point appears. It is longer than the f344 wedge, so the shape grows instead of continuing to close.
- **f346–347:** The hairline holds and brightens, with a pale greenish tint. The opening hairline at f20–25 was white/warm.
- **f348–349:** It retracts to the point.
- **f350–352:** Spark.
- **f353–360:** Black.
- The intro took about 62 frames (f13–75). The outro takes about 22 frames (f331–352).

**INFERRED:** The hairline's out-animation starts from full length instead of from the length of the closing V.

**Smallest test:**
- Measure the length of the white shape per frame for f338–352; it should only decrease.
- Crop the type region at full resolution for f330–340 to see the order in which letters go out.

### Issue J: Long static stretches

**Severity:** needs a real-time judgement.

**OBSERVED:**
- **f76–96:** The block is still and there is no visible push. Mark width is about 45 → 46 thumbnail px.
- **f241–330:** The camera is still (about 43–45 px), with only type and light events. The stretch f277–330 (about 2.2 s) is visually unchanged at thumbnail size.
- **Glints:** I cannot resolve a glint travelling along the cut or the lower cut. At most there is a bright spot on the upper-left of the V at about f286–290.

**INFERRED:** These stretches are the likely sources of the MEDIA-FREEZE fail. If the glints are this faint, the final hold will play as a freeze.

### Issue K: The colour strands read as two wings, not rays toward the camera (f114–132)

**Severity:** weakens; the depth read needs real time.

**OBSERVED:**
- **f106–113:** The gold strand leaves the bottom point of the V and runs down and to the left across the face.
- **f114–132:**
  - The red strands fan mostly up and to the left, the orange mostly to the right and upper right. This is the "wings" shape in contact f132.
  - The faces stay visible as hard-edged panels; by f132 they are only partly see-through.

**Why it may read wrong:** At thumbnail size, nothing makes the strands look as if they come out of the screen. The gold line looks drawn on the face.

**Smallest test:** At normal speed, check whether the strands get longer and wider toward the frame edges. Alternatively, project the strand start and end points and check that they spread out from the vanishing point.

### Other polish notes
- **f46–55:** The red fill starts as a detached vertical red bar at the far left, with black between it and the V, before it widens to the right.
- **f169–192:** The colours are sorted (red top/upper-left, orange bottom/lower-right), but the frame is mostly red. I cannot see a vermilion middle band at this size.
- **f262 and f295 (contact):** The bottom edge of the white V looks stepped or ragged compared with f327.
- **Black frames:** f1–12 (0.5 s) at the head and f353–360 (0.33 s) at the tail. These are probably part of the MEDIA-BLACK fail.
- **onion.png:** The mark's area is covered by an unexplained black rectangle, so the file cannot show the arcs of the mark. It only shows the strand act and where the convergence point ends.

---

## 2. Against the stated intent

**Shown:**
- Dark frame and spark (f1–13).
- Hairline grows from the spark (f13–25).
- Faces fill from left to right (f46–75).
- An accelerating push toward the cut (about f100–141).
- The window goes dark with a thin lit edge (f105+).
- Gold strand from the bottom point of the cut (f106–113).
- Colour strands by face: red on the left, orange on the right (f114+).
- Strands go parallel and end at a slant (f164–192).
- A single gold strand (f195–199).
- Keystone widens from the strand while the camera is already pulling back (f200–240).
- Red from the lower left and orange from the upper right (f210–228).
- Keystone turns to colour, bottom to top (f241–247).
- Cut lights edge first (f248).
- Letter-by-letter type, with STUDIOS starting while MICAF is at "MI" (f253–276).
- The outro order: faces, lower cut, upper cut to hairline, spark, black (f331–353).

**Not shown, or contradicted:**
- The cut tears open over about 2 frames, and the lower cut lags by about 1 frame (Issue F).
- The white flares before clearing from the centre (Issue G).
- The faces vanish in about one frame instead of fading to see-through (Issue A).
- The point does not cross the frame; it rises and reverses (Issue A).
- The roll is not "quickly at first and slowing" (Issue B).
- The strands relight before "the last strand", and the strand jumps across the cut (Issue C).
- The beams read as a spray (Issue E).
- No glint along either cut is legible (Issue J).
- The type does not visibly wipe back letter by letter (Issue I).
- The hairline lengthens before it runs back (Issue I).
- The mark's colour does not match between Act 1 and the end (Issue D).

**Cannot judge from stills:**
- Whether the strands read as coming toward the camera.
- Whether the strands go out farthest first.
- Whether the wall pushes closer and widens.

## 3. Must be checked at normal speed (review.mp4)
- Whether the f25–27 opening reads as a tear or a pop.
- Whether the f145 stall is visible as a hitch.
- How the roll feels (f164–192).
- Whether the holds at f76–96 and f277–330 read as frozen.
- Whether the glints read at all.
- Whether the outro (f331–352) feels rushed after a 2 s hold.
- The f19 tint and the f249–251 halo flash.
- The length of the head and tail black.
- Any sound (the strips cannot show it).

## 4. Most important single problem
The middle passage (f141–172) never flows as one move: the faces vanish in about one frame (f141→f142), the motion nearly stops at f145–146, the convergence point climbs and turns back instead of crossing the frame, and the roll only starts after a near-stop at horizontal (f168–172), so the film's main move stalls three times.