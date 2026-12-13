# Critic 2: notes on MICAF ident 01, Direction A "Light in the cut", blocking v08 (320x180)

(Zero-context critic, 2 Dec 2026. It read only CRITIC_BRIEF.md and the review files it names. Evidence only: these
notes are not approval, and each claim is checked against measurement in BLOCKING_V08_REPORT.md §5.)

**What I read:** only `CRITIC_BRIEF.md`, `strips/strip_01.png` to `strip_04.png` (f1–360), `onion.png`, `motion.png` and `contact.png` in `/Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v08/review/`.

**Limits:**
- The strip thumbnails are about 160x90 px. Pixel positions and angles below are my estimates on that scale (±1–2 px) and are marked as such.
- `onion.png` is no use for arcs here. The full-frame strand wall fills it, and only the lockup text, a dark block over the mark and a pale diagonal band (strand/keystone axis) can be made out. I drew no conclusions about arcs from it.
- The "faint pulses along the strands" cannot be seen at this size. I make no claim about them.

---

## Beat by beat against the intent

### Beat 1: dark frame, spark (f1–14). **Delivered**
- OBSERVED: f1–12 are pure black (0.5 s). At f13 a single-pixel spark appears left of centre and low, at about (70,52)/(160,90). At f14 it is slightly larger.

### Beat 2: hairline tears open along the cut and widens from the hairline (f15–27). **Mostly delivered, with two questions**
- OBSERVED: from f15 to f25 the spark stretches into a diagonal hairline (lower-left to upper-right), lengthening fairly evenly from about 3 px to 26 px as a warm halo builds. Between f25 and f27 the line becomes the full white V-wedge.
- **Issue 2a: f25–27.**
  - What happens: 11 frames of drawing the line, then about 2 frames for the opening.
  - Why it may read wrong (timing): the widening is the "tear", but at 24 fps this may read as a pop, not as the cut opening.
  - Severity: polish. Must be judged in real time; it may be the intended snap.
  - Test: play f22–30 at normal speed, and look at f24–28 at full resolution.
- **Issue 2b: f19.**
  - What happens: for one frame the hairline and its halo turn pink-magenta. f18 and f20 are white-gold.
  - Why it reads wrong (light/continuity): a single-frame hue change reads as a flicker.
  - Severity: polish.
  - Test: sample the line's hue over f17–21.

### Beat 3: a second, lower cut strikes a moment later (f27–36). **Delivered in shape, the timing is doubtful**
- OBSERVED: a dot appears below-right of the V at f27, becomes a slash at f28–29, and flares amber-gold at f30–32 (the luma bump in `motion.png` is at about f31). It settles to white by f33–36. The glow then fades while nothing moves, f37–45.
- **Issue 3: f26–28.**
  - What happens: the lower cut starts one frame after the V finishes opening.
  - Why it reads wrong (timing): at speed the V opening and the lower strike may merge into one event, so "a moment later" is lost.
  - INFERRED: the amber flare is a different colour from the white upper cut, and it uses the colour that later belongs to the gold strand.
  - Severity: weakens if confirmed at speed.
  - Test: watch f20–40 at normal speed and count whether two distinct strikes are felt. Also sample the slash's hue over f29–34.

### Beat 4: faces fill with a left-to-right sweep (f46–72). **Delivered**
- OBSERVED:
  - A thin red bar appears at the mark's left edge (f46), separate from the V with black between them.
  - The bar grows rightward and meets the V at about f55–56.
  - By f61 the block shows a red-to-orange gradient.
  - From f62 to f72 the orange end creeps to the final right edge. I estimate about 77% of the width is covered by f61 and the last 23% takes f61–72, so the sweep eases out.
  - The leading edge is soft and streaky (contact f66).
  - The full mark then holds f73–96 (1 s) with almost no frame-to-frame change.

### Camera "pushes toward the cut, accelerating" (f37–144). **Literally delivered, but it probably reads as static and then a rush**
- OBSERVED: mark width in the thumbnails is about 44 px at f73, about 46 at f97 and about 50 at f108. After that it about doubles over f113–132 and fills the frame by about f139. In `motion.png`, global pan speed is at zero up to about f145, and frame-to-frame change is near zero until about f115.
- **Issue 4: f37–108.**
  - What happens: about 3 s in which the only motion is glow, the fill and the cut clearing. Then about 1.5 s carries almost all of the push.
  - Why it reads wrong (timing): the ease-in is so long that the push may not register before f110. It would then feel like a sudden lunge, not one accelerating move.
  - Severity: weakens. Must be judged in real time.
  - Test: plot the mark's bounding-box width per frame over f73–145, and ask a viewer at normal speed when they first notice the camera moving.

### Beat 5: the cut's white clears from its centre outward and leaves a thin lit edge, a dark window (f97–108). **Delivered, but fast and preceded by spill**
- OBSERVED:
  - f97–102: the white at the top of the V brightens into a bloom that spills above the mark's top edge, onto the black outside the mark.
  - f103: a dark hole opens in the V's centre.
  - f104: the window is dark with white edges.
  - f105–108: the edges are thin.
- **Issue 5a: f97–102.**
  - What happens: white light spills outside the mark's outline before the clear.
  - Why it reads wrong (light): it reads as a flare from the mark rather than light held in the cut.
  - Severity: polish.
  - Test: a mask of luminance outside the mark's silhouette over f95–105.
- **Issue 5b: f102–105.**
  - What happens: the whole centre-outward clear takes about 3 frames.
  - Why it may read wrong (timing): at speed it may read as a blink.
  - Severity: polish. Must be judged in real time.
- I cannot judge whether the window has texture at this size.

### Beat 6: one gold strand leaves the bottom point and runs toward the camera (f109–112). **Delivered in silhouette; hard to read as gold or as its own element**
- OBSERVED: a thin pale line leaves the V's bottom point and extends down-left past the mark's lower edge, f109–112. At thumbnail scale it is close in tone and angle to the white lower slash and to the V's long arm, and looks almost collinear with that arm.
- **Issue 6: f109–114.**
  - What happens: as above, the strand is hard to separate from the existing lines.
  - Why it reads wrong (legibility): the gold strand is the thread the whole piece is built on, and here it may read as the cut's arm extending.
  - Severity: weakens.
  - Test: full-resolution crops of f108–115, with the hue of the new line against the slash.

### Beat 7: coloured strands leave the faces group after group, outward from the cut, in their face's colour, like rays (f113–132). **Colour delivered; the "rays from the mark" read is doubtful**
- OBSERVED:
  - The first red strands appear at the left face's lower-left (f113–114).
  - From f115 the red fans left and down-left.
  - The orange leaves mainly from the right face's upper-right as a tight bundle angled up-right.
  - Density builds through f132. Left/red and right/orange are respected.
- **Issue 7: f115–126.**
  - What happens: the burst is lopsided. A tight orange bundle goes up-right and a wide red fan goes left and down.
  - Why it reads wrong (composition): together they make a wing- or bird-like silhouette rather than rays radiating from one cut.
  - INFERRED: the strands do not all project away from a single point at the cut; their directions differ per face, or the point they appear to come from is off the cut.
  - I cannot see "group after group, outward from the cut" (ordering) at this scale.
  - Severity: weakens. Must be judged in real time.
  - Test: extend the strands per frame over f115–126 and see whether they intersect in one region at the cut.

### Beat 8: faces fade and turn see-through over about 0.5 s; the camera passes into the strands without pausing (f127–144). **Fade delivered (about 14 frames); entry has a kick**
- OBSERVED:
  - The orange face is visibly see-through at f127–132.
  - At contact f132 the left (red) face is already much fainter than the right.
  - By f133–138 both faces are faint, and the white V edges stay fully opaque.
  - f139–144: the V edges become long thin lines across the frame, gone by f145. There is no visible pause.
- **Issue 8a: f127–138.**
  - What happens: the left face appears to fade earlier than the right.
  - Why it reads wrong (continuity): the dissolve is uneven.
  - INFERRED: this may just be because the red is darker.
  - Severity: polish.
  - Test: mean alpha/luma of the left vs right face regions per frame.
- **Issue 8b: f143–147.**
  - What happens: in `motion.png`, frame-to-frame change jumps from about 0.04 to about 0.20 within about 4 frames at f145.
  - Why it reads wrong (timing): a kick at the crossing rather than a continuous acceleration. The brief's VID-PAN-KICK warning is consistent with this.
  - Severity: weakens. Must be judged in real time.
  - Test: watch f135–155 at normal speed.

### Beat 9: a burst converging on a point that drifts down through the centre and then sweeps out of frame (f145–163). **Partly delivered; the point may reverse**
- OBSERVED (estimated):
  - f145–147: the convergence point sits low, at about y 60/90.
  - f149–150: it sits higher, at about y 42.
  - f151–160: it moves back down.
  - f161–163: it leaves through the bottom/lower-left.
  - Mean luma falls from 0.40 (about f143) to about 0.18 (about f161).
- **Issue 9a: f145–150.**
  - What happens: the point appears to jump up about 20% of frame height and then descend.
  - Why it reads wrong (physics/continuity): the intent asks for one drift down through the centre. An up-then-down reversal at the most violent moment reads as a bump.
  - Severity: weakens. Confidence is medium.
  - Test: per-frame vanishing point (least-squares intersection of detected lines) over f140–165.
- **Issue 9b: f143–161.**
  - What happens: the frame loses more than half its brightness exactly as we enter the light.
  - Why it may read wrong (light): it works against "a promise of light".
  - Severity: polish/weakens. Must be judged in real time.

### Beat 10: view turns and banks, strands become parallel and roll on, quickly then slowing, to a slant; colours sorted deep red to vermilion to orange (f161–199). **Delivered approximately**
- OBSERVED (estimated angles):
  - Near-parallel by f164 (about −15°).
  - Through horizontal at about f166–168.
  - About 12° at f169, about 32° at f180, about 40–50° over f181–192, about 60° by f196.
  - The rate seems to fall (about 5°/frame early, under 1°/frame late) and is steady by about f196.
  - Red is upper-left and orange lower-right, but at this size it reads as two bands rather than a graded red, vermilion, orange sweep.
- Issue 10 (colour sort): polish. Test: hue profile taken across the strands at f175 and f185.
- Test for the roll easing: dominant orientation per frame (structure tensor) over f160–200.

### Beat 11: the wall pushes closer and widens; strands go out from the outer edges inward toward the gold one, the last few one at a time (f181–196). **Not visibly delivered**
- OBSERVED:
  - f181–185: strands thicken and spread, so the push and widening read.
  - f186–191: all strands dim together across the whole frame.
  - f190–192: the survivors include strands near the right edge (orange).
  - f193: about three strands, two left of centre and one at the right.
  - f194: two strands.
  - f195: one strand plus a faint one.
  - f196: a single gold strand.
  - The gold strand is clearly visible at f161–165, moving up out of the top. I cannot identify it anywhere in f166–192.
  - `motion.png` pan speed hits its maximum at about f192 and oscillates to about f200.
- **Issue 11: f186–196.**
  - What happens: the thinning reads as a global fade, not edge-to-centre removal. The survivors are not grouped around a visible gold strand, and they seem to change position between f192 (right half) and f193 (left of centre).
  - Why it reads wrong (continuity/legibility): the single gold strand appears rather than being arrived at, which breaks the logic the cut depends on.
  - Severity: blocks this beat if the count test confirms it, and weakens at minimum.
  - Test: per frame over f180–200, count the strands and measure each one's distance from the gold strand, using a gold-hue mask to track the gold strand. Also compare f191–194 at full resolution.

### Beat 12: a single thin gold strand runs edge to edge, still drifting outward as the cut lands (f196–199). **Strand delivered; the drift is not**
- OBSERVED: the strand's bottom and top intercepts stay at about x 57–59 and 120–124 over f196–199. It is essentially stationary, at most about 1 px of movement in 4 frames.
- **Issue 12: f196–199.**
  - What happens: the strand barely moves for 4 frames.
  - Why it reads wrong (timing): it may read as a hold before the cut, against "still drifting outward as the cut lands".
  - Severity: weakens. Must be judged in real time.
  - Test: strand intercept per frame over f190–200.

### Beat 13: cut; the strand widens into the keystone of light with a glowing edge; the camera is already pulling back (f200–216). **Delivered; strong match on the shared diagonal; possible scale bounce**
- OBSERVED:
  - f199 to f200: the strand and the keystone share the same diagonal, and a tail of the strand continues from the keystone's lower end through f203.
  - The keystone's bounding width grows from about 50 px (f200) to about 87 (f204), then shrinks to about 62 by f216 as it moves toward the lockup position.
  - The glowing edge is visible.
- **Issue 13: f200–216.**
  - What happens: the keystone grows, then shrinks.
  - Why it may read wrong (timing): the net on-screen scale goes in, then out. It may read as a push-in, then a pull, not as "already pulling back".
  - INFERRED: the brief's camera_B CAM-EASE-ENDS-START fail may simply reflect the intended moving start.
  - Severity: polish/weakens. Must be judged in real time.
  - Test: keystone area per frame over f198–220.

### Beat 14: red beams rise from the lower left and build the left piece; orange beams descend from the upper right and build the right piece (f210–240). **Direction delivered; the "beams" read as debris**
- OBSERVED:
  - Red short dashes appear lower-left from about f210–211 and stream up-right along the keystone's axis.
  - Orange dashes appear upper-right from about f213–214 and stream down-left.
  - The pieces accumulate f223–228.
  - At f229–240 (contact f229) the left piece's left edge and the right piece's right edge are still streaky and feathered. The faces look solid from about f241.
- **Issue 14a: f210–228.**
  - What happens: the beams are short broken flecks scattered over a wide band.
  - Why it reads wrong (legibility): they read as sparks or debris rather than beams, which works against "precision".
  - Severity: weakens. Must be judged in real time; streaks may join up at speed.
- **Issue 14b: f226–240.**
  - What happens: the built pieces keep streak texture and feathered outer edges.
  - Severity: polish.
  - Test: full-resolution crop of f229 and f240.

### Beat 15: the keystone turns from light into its colour bottom to top; then the cut lights white, edge first, with no spill (f241–252). **Delivered**
- OBSERVED:
  - The cream area recedes toward the keystone's upper end over f241–245.
  - f246–247: the mark reads as a red/orange "M" with a black V notch.
  - f248: white V edges appear. f249: grey half-fill. f250: full white.
  - Mean luma steps down at about f246, and there is a small pan-speed blip at about f247.
- **Issue 15: f245–248.**
  - What happens: a 2-frame dark-cut gap with a luma step.
  - Why it may read wrong (timing): it may read as a flicker between the two events.
  - Severity: polish. Must be judged in real time.
- Spill outside the mark at f250–252 cannot be judged at this size.

### Beat 16: MICAF then STUDIOS letter by letter, STUDIOS starting while MICAF is still arriving (f253–276). **Delivered**
- OBSERVED: M appears at f253. The S of STUDIOS appears at f256, when only "MI" is lit. MICAF is complete by about f262–264, and STUDIOS by about f274.

### Beat 17: glint along the cut's edge, then along the lower cut (about f286–300). **Cannot be judged from the strips**
- OBSERVED: only a brighter fleck at the V's upper-left over about f287–291. Its travel, the lower-cut glint and any spill (the brief lists PLAN-GLINT-SPILL) are not visible at this size.
- Test: full-resolution crops of f284–302.
- OBSERVED: f301–330 is a fully static lockup (1.25 s) after the glint. Whether this reads as a confident hold or a freeze must be judged in real time.

### Beat 18: letters out in reverse, faces wipe away the way they came, lower cut out, upper cut closes into a hairline that runs down into the start point without growing, spark flares and fades into black (f331–360). **Order mostly delivered; compressed, and the wipe does not mirror the arrival**
- OBSERVED:
  - The letters go out from the end of each word, f331–339 (12 letters in about 9 frames). Arrival took about 22 frames.
  - The face wipe starts in the same frame, f331, as a black bite at the mark's upper right that spreads diagonally (f332–335).
  - Orange and red corner fragments remain at f336–337 and are gone by f339.
  - The lower slash goes out at f340–341.
  - The V narrows to a hairline over f342–345.
  - The hairline shortens toward its lower-left end over f345–348 without growing, with a warm tint at f346.
  - The spark is at f349, flares at f350, fades over f351–352, and black follows from f353 to f360.
- **Issue 18: f331–341.**
  - What happens:
    - Letters, faces and lower cut overlap within about 10 frames.
    - The faces leave with a diagonal bite from the upper right and leave corner fragments, rather than as a right-to-left reverse of the f46–72 vertical-edged sweep.
  - Why it reads wrong (continuity/timing): the close is not a mirror of the open, and its compression may read as a collapse rather than a deliberate close.
  - Severity: weakens. Must be judged in real time.
  - Test: f330–341 at full resolution placed next to f46–72 reversed.
- **Note (polish): f13 vs f349.**
  - OBSERVED: the end spark sits at about (70,45). The start spark sat at about (70,52).
  - INFERRED: relative to the mark this is the same point, because the lockup frames the mark about 7 px higher to make room for the text. On screen, though, the bookend is about 8% of frame height off.
  - Test: overlay f13 on f349.

---

## Needs real-time viewing (not judged here)
- The f25–27 tear.
- Whether the two strikes feel separate (f26–30).
- Whether the slow push is perceived before about f110.
- The speed of the clear (f102–105).
- The wing read (f115–126).
- The entry kick (f143–150).
- The luma drop (f143–161).
- The roll's easing (f164–196).
- The strand hold before the cut (f196–199).
- The keystone scale bounce (f200–216).
- Whether the build reads as beams (f210–228).
- The dark-cut gap (f246–247).
- The lockup hold (f301–330).
- The compression of the exit (f331–352).
- The flare length of the final spark (f349–352).
- The pulses along the strands.
- Anything about sound.

## Measured QC in the brief: what the frames suggest (INFERRED only)
- MEDIA-BLACK: f1–12 and f353–360 are black, which the intent asks for.
- MEDIA-FREEZE: possible windows are f73–96, f196–199 and f301–330. I cannot see which window the check measured.
- PLAN-BAR-ONEBYONE and PLAN-GATHER-SPREAD: consistent with Issue 11.
- PLAN-FACE-SAT: consistent with Issue 14b.
- VID-PAN-KICK: consistent with Issue 8b.

## Most important single problem
The gather into the gold strand (f186–196) reads as a global fade with survivors near the edges and a jump around f192–194. The gold strand cannot be traced through f166–192, so the single strand the cut is built on appears rather than being arrived at.
