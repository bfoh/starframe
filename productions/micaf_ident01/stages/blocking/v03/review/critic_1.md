# Zero-context critic 1: blocking v03

Saved by the main session from the agent's final report (agent a8c95ef24ab37ae05, 30 Nov 2026). The critic read only
`review/` (CRITIC_BRIEF.md, strips 01–04, onion, motion, contact). Its notes are evidence, not approval. The main
session's checks against measurements are in `../BLOCKING_V03_REPORT.md` §4.

---

MICAF ident 01, Direction A "Light in the cut", blocking v03 (320x180, 360 frames, 15 s). Zero-context critic report.

I read only CRITIC_BRIEF.md, strips/strip_01–04.png, onion.png, motion.png and contact.png in /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v03/review/. Sizes and positions below are approximate: I read them off 160x90 strip thumbnails. Frame positions taken from motion.png are my estimates from the plot's geometry, accurate to about ±3 frames. There are no scores and no approval in this report.

---

## The three most serious issues

### 1. f121–145: the "light in the cut" stops being light just as the camera pushes into it, so the pass through the cut does not read
- **OBSERVED:**
  - f37–120: the V cut is pure white with a large bloom.
  - f121–126: it is still white.
  - f127–132: it turns cream.
  - f133–138: it turns light peach.
  - f139–144: it is a salmon/orange triangle with a darker orange border, like the inner walls of a wedge (contact f132 shows the cream stage).
  - Meanwhile the broken-up surface around it (f121–144) has cream and yellow streaks about as bright as the V. By f139–144 the V is no longer the brightest thing in frame.
  - f144 to f145: the triangle fills the top of the frame, then the frame is all salmon/red streaks, with the triangle's dark border edge visible only in the lower-left corner of f145–146.
- **Why it reads wrong (light, continuity, intent):** the camera is supposed to push "toward the light in the cut" and pass "through the cut". In these frames the goal loses its light and becomes a coloured face that matches the streaks. The entry into the bar field therefore reads as flying into the broken surface, not through a lit opening.
- **Severity:** blocks.
- **Smallest test:** per frame f100–145, measure mean luminance inside the V mask against the mean luminance of the block's streaks, at fixed exposure. If the V drops to or below the streaks before about f139, this is confirmed. Then look at f135–147 at normal speed to see whether "through the cut" reads.
- **INFERRED:** either the V is a solid wedge whose inner walls are lit like the block, so the camera sees walls rather than emission as it gets close, or the emission/exposure balance changes over the push. Not verified.

### 2. f131–180: the bar field reads as total change every frame, and red near / orange / gold far is not visible
- **OBSERVED:**
  - Frame-to-frame change (motion.png) climbs from about f115 to a peak of 0.248 at about f160 and stays high until about f169. A red dashed band marks about f131–169.
  - Mean luma rises from about 0.05 to a peak of 0.508 at about f150, then falls to about 0 by about f175. That is the brightest moment of the film followed by a near-black collapse within roughly 1 s.
  - In the strips (f145–168) I cannot follow any single bar from one frame to the next. The pattern looks re-dealt every frame.
  - Colour: f145–150 reads pink-salmon rather than red. f151–168 is mixed orange and cream. Many bars are neutral grey (f157–177, contact f164; the onion is full of grey trails). I see no near-to-far ordering by colour.
  - A wide orange slab crosses the right side (about f159–168) and is gone at f169, while a chunky orange bar sits lower-left (f169–173) and dims to brown by f174.
  - The pan-speed trace runs off the top of the plot for about f131–169, as it does on the black frames at the start and end. The plot therefore gives no usable camera-speed reading for the field.
- **Why it reads wrong (timing, light, composition):** a "field of slanted bars of light" with depth needs bars the eye can track and a clear colour-by-depth order. Total per-frame change risks strobing or noise at 24 fps. The grey bars break the red/orange/gold palette.
- **Severity:** weakens as seen in stills. It blocks if strobing is confirmed at normal speed. This must be judged in review.mp4 at normal speed; the strips cannot show it.
- **Smallest test:** track 3 named bars by hand across f146–160 and compare how far each moves per frame with the gap between neighbouring bars. If it moves farther than the gap, it will strobe. Separately, render one frame (about f150) with bars coloured by depth to check that red really is nearest and gold farthest.
- **INFERRED:** bars move too fast relative to their spacing, close to the camera. The grey bars may be distant bars losing colour to depth falloff or defocus. Not verified.

### 3. f283–360: static hold with no visible glint, then a 14-frame exit that ends on two hairlines and two sparks
- **OBSERVED:**
  - f283–343 (about 2.5 s): the lock-up is unchanged in every strip frame. I see no glint on the cut, and frame-to-frame change in motion.png is flat over this range.
  - f344–350: faces and type fade to dark maroon in place while the V stays white.
  - f349–351: the V collapses in about 2 frames.
  - f351: two separate parallel hairlines (the main cut and the lower slash).
  - f351–357: both shrink at the same time into two dots (f357).
  - f358–360: black (3 frames).
  - The lower-left dot is near the opening spark's horizontal position. The whole mark sits a few pixels higher in the lock-up than in the opening, so on screen it appears higher than the f13 spark.
- **Why it reads wrong (intent, timing):** the intent asks for a single glint, for the cut to close "into a hairline" that runs back to its start, and for "a last spark". The frames show no glint, two hairlines and two final points. The whole exit is about 0.6 s after a 2.5 s motionless hold, so the closing gesture is the most compressed beat in the film.
- **Severity:** weakens. The missing glint becomes "blocks" if it is confirmed absent rather than too small to see.
- **Smallest test:**
  - Crop the cut at 4x for f283–343 and look for any brightness travelling along it.
  - Count the lit connected components in f351–357 (the intent implies 1).
  - Compare the centroid of the f13 spark with the last lit pixel in f357.
  - Play f330–360 at normal speed.
- **INFERRED:** the lower slash's close is keyed in parallel with the main cut instead of before it. The glint may exist but be below what 320x180 thumbnails show. Not verified.

---

## Further issues

**4. f25–27: the hairline becomes the V in 2 frames.**
- **OBSERVED:** f25 is a thin diagonal line (it matches the V's long arm). f26 is a half-open flag shape. f27 is the full V.
- **Why:** "the cut widens from the hairline" happens in about 83 ms, so it is likely to read as a swap rather than a widening.
- **Severity:** weakens; check at normal speed.
- **Test:** white-pixel area per frame f24–30. A jump of more than 3x in one frame means a pop.
- **INFERRED:** the open is keyed as a near-step. I cannot tell whether the failing PLAN-ENTRY-STEP in the brief refers to this or to the f144/145 entry.

**5. f27–36: the second, lower cut overlaps the widening instead of coming "a moment later".**
- **OBSERVED:** the lower slash appears as a dot at f27 (the same frame the V completes), grows f28–30, is longest and yellow-tinted f31–32, then is visibly shorter f33–36.
- **Why:** there is no gap between the two events, and the length overshoot-and-retract may read as a flicker.
- **Severity:** weakens/polish.
- **Test:** slash length per frame f27–40, and a check at normal speed.

**6. f37–108: about 3 s with almost nothing moving.**
- **OBSERVED:** after the cut opens, the framing is essentially fixed. The block is about 44 px wide at f73 and about 49 px at f108 (of 160). Frame change in motion.png is near zero from about f36 to about f115. The only event is the uniform fade of the faces (f44 first trace, through dull maroon f49–60, full at about f84).
- **Why:** an accelerating push that spends 1.5 s at an imperceptible rate can read as a hold followed by a lurch. Width grows about 0.8 px/frame (f109–120), about 2.8 px/frame (f121–132), then more than 10 px/frame (f133–139).
- **Severity:** weakens; pacing must be checked at normal speed.
- **Test:** plot block width per frame f60–145 and compare it with the planned ease.

**7. f169–177: the bars do not clearly go out one by one.**
- **OBSERVED:** several thin grey bars on the left dim together (f169–177), and the orange chunk fades over f169–174. The lone gold bar is alone from about f178.
- **Severity:** weakens.
- **Test:** count the lit bars per frame f160–180. "One by one" should step down by 1, not drop in groups.

**8. f180/181: the cut on the gold bar.**
- **OBSERVED:** between f180 and f181 the bar becomes longer and looks shallower in angle. It then widens into the cream middle piece within about 6 frames (f181–187). Pan speed spikes to 271 %W/s at about f182, and mean luma steps up at about f185.
- **Why:** if this is the intended "Cut.", it is a near-match that does not quite match, and may read as a jolt rather than a clean cut.
- **Severity:** weakens if confirmed.
- **Test:** overlay f180 and f181 and measure the bar's angle and end points; watch at normal speed.

**9. f238–245: the keystone change and the white cut.**
- **OBSERVED:**
  - From f238 the black notch at the top fills with dark grey, then mid and light grey (f238–243). It is white at f244–245.
  - The middle piece changes from cream to its colour in only about 4–5 frames (f241–245). A bottom/top split is just visible at f242.
  - The cut begins greying before the keystone starts changing.
- **Why:** the intent's sequence is keystone colour bottom-to-top, its light goes out, then the cut lights white. Here the order overlaps, the bottom-to-top direction is too brief to read, and the grey ramp looks like an unlit placeholder.
- **Severity:** weakens.
- **Test:** for f236–248, plot per frame the height of the colour boundary in the middle piece and the mean value in the notch.

**10. f16–25: the hairline's colour wanders.**
- **OBSERVED:** pinkish-magenta halo at f19 only; yellow-green tint f23–25. Intent: white.
- **Severity:** polish, but a one-frame hue change at f19 may flicker at speed.
- **Test:** hue of the line's pixels per frame f15–26.

**11. f34–120: the bloom softens the block edge.**
- **OBSERVED:** a large white bloom around the V spills above the block's top edge (contact f66, f99), so the top edge and the V's top are undefined. The lock-up (f253+) has a crisp V with no bloom.
- **Severity:** polish at blocking.
- **Test:** compare edge sharpness along the block top at f99 and f262.

**12. f184–237: the middle piece "made of light" is a flat cream fill.**
- **OBSERVED:** no glow at all, unlike the heavy bloom on the opening cut.
- **Severity:** polish; light is not this stage's job, but the two "lights" are treated differently.

**13. f254–282: MICAF is the weaker line of type.**
- **OBSERVED:** MICAF (red) looks smaller and lower in contrast on black than STUDIOS (orange) (contact f295).
- **Severity:** polish. If this is the approved lock-up, disregard; check against the logo.

**14. Onion and arcs.**
- **OBSERVED:** onion.png shows only straight, parallel trails at a single angle. There are no arcs anywhere; all motion is along one diagonal or along the lens axis. The logo area appears as a black silhouette over the trails, so the onion tells nothing about the lock-up moves.

---

## Timeline (OBSERVED)
- **f1–12:** black.
- **f13–15:** a 1–2 px spark slightly left of and below centre.
- **f16–25:** a hairline grows up-right from the spark (pink halo f19, yellow-green f23–25).
- **f26–27:** the hairline opens into the white V.
- **f27–36:** the lower slash appears (dot at f27), grows, peaks with a yellow tint at f31–32, then shortens.
- **f37–48:** V and two slashes, static, large bloom.
- **f44–84:** the block faces fade up uniformly (dark maroon, then full red-to-orange).
- **f73–108:** framing almost unchanged.
- **f109–120:** diagonal streaks appear on the surface (right half first); the push becomes visible.
- **f121–132:** the push speeds up; the V goes cream; red glow around the block.
- **f133–144:** fast push; ragged edges; the V turns peach, then salmon with a dark border, and fills the top of frame.
- **f145–156:** the frame is filled with diagonal salmon/orange/cream streaks (peak brightness about f150).
- **f157–168:** black gaps; orange, cream and grey bars; a wide orange slab crosses the right side.
- **f169–177:** bars dim and drop out, partly in groups.
- **f178–180:** a single thin gold bar.
- **f181:** probable cut (the bar is longer and its angle shifts).
- **f181–187:** the bar widens into a cream parallelogram with a notched corner, cropped by the top edge.
- **f187–198:** hold.
- **f199–216:** red streak-beams from lower-left (from f199) and orange from upper-right (from f203); pull back.
- **f217–228:** the beams consolidate into the left (red) and right (orange) pieces, ragged until about f222, solid by f223; the pull back settles.
- **f229–237:** M shape with a black notch.
- **f238–244:** the notch greys up to white.
- **f241–245:** the keystone turns to colour; full mark at f245.
- **f246–253:** hold.
- **f254–282:** MICAF letter by letter from f254; STUDIOS begins at f261 (while MICAF is at "MIC"); complete at about f282.
- **f283–343:** static lock-up; no glint visible.
- **f344–350:** faces and type fade in place.
- **f349–351:** the V collapses into two hairlines.
- **f351–357:** the hairlines shrink to two dots.
- **f358–360:** black.

## Against the intent
**Shown:**
- dark frame (f1–12)
- spark (f13–15, very small)
- hairline tearing along the cut (f16–25)
- white V and two slashes (f37+)
- red-to-orange faces filling (f44–84)
- surface breaking into streaks of its own colours (f109–138)
- field of slanted bars filling the frame (f145–156)
- bars thinning (f157–177)
- single gold bar (f178–180)
- bar widening into the middle piece (f181–187)
- pull back with red beams from lower-left building the left piece and orange from upper-right building the right (f199–228)
- the cut lighting white (f244–245)
- MICAF and STUDIOS letter by letter with STUDIOS overlapping (f254–282)
- faces and type leaving (f344–350, as a fade in place)

**Partly shown:**
- the cut widening from the hairline (2 frames, f25–27)
- second cut "a moment later" (it overlaps, f27)
- push accelerating (imperceptible to about f108, then steep)
- bars going out "one by one" (partly in groups)
- the "Cut." (probable at f180/181; readability unknown)
- keystone bottom-to-top colour change (about 4 frames, f241–245)
- the order: keystone, light out, cut white (they overlap; grey notch from f238)

**Not shown:**
- the push ending "toward the light in the cut" (the V loses its white, f127–144)
- the camera visibly passing through a lit cut (f144–145)
- red near / orange / gold far as depth (salmon, mixed, grey bars)
- a single glint down the cut (nothing visible f283–343)
- the cut closing into one hairline back to its start (two hairlines, f351–357)
- a single last spark (two dots, f357)

**Needs real-time viewing (cannot be judged from strips):**
- push speed and lurch
- strobing in the bar field
- whether f181 reads as a cut
- keystone readability
- type rhythm
- glint presence at full resolution
- the exit's pace
- the 3-frame black tail
- the intended feeling (precision, a promise of light, a studio that opens stories)

## The single most important problem
The white light in the cut, which the whole first half pushes toward, turns into a salmon face the same colour as the broken surface (f127–144), so the camera's pass "through the cut" into the bar field (f144–145) does not read as entering light.
