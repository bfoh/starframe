# Critic 8 (zero-context), blocking v11, 3 Dec 2026
Saved verbatim. It read only `CRITIC_BRIEF.md` and the images it points to. Its notes are evidence, not approval;
recorded with `gate.py record-critic`. My measurements of its claims are in `critic_checks.md`.

---

MICAF ident 01, blocking v11 (320x180): zero-context critic report

What I read: CRITIC_BRIEF.md, strips/strip_01–05.png (every frame, f1–f408), contact.png, motion.png and onion.png, all in /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v11/review/. I opened nothing else.

Limits:
- Strip cells are about 160x90, so single-pixel strands and small offsets are at the edge of what I can see. Where my confidence is low, I say so.
- onion.png overlays the whole film and is too busy to give per-beat arcs.
- I cannot play video. Pace, strobing, shimmer, the "pulses of light" and how long the vertical moment feels all need review.mp4 at normal speed.

---

## 1. f100–153: the mark becomes strands and unfolds into the wall

OBSERVED
- f97–102: the white V is solid, with a bloom spilling above the mark.
- f103: a dark spot opens at the centre of the V. By f106 the V is dark with a thin white rim, so the white clears from the centre outward as intended.
- f107–109: a thin light line appears along the slash. Red and orange slivers sit parallel to it (the cut edges taking the face colours).
- f110–114: the line grows outward both ways and reaches the top and bottom frame edges at about f114.
- f114–121: the gold line is alone edge to edge over the solid mark, which now has a black V notch. That is about 7 frames (0.3 s).
- f122–125: stripes appear first on the orange (right) face, next to the line. The red face starts striping about f126–130. In the thumbnails the right side leads by 3–4 frames (low confidence).
- f130–136: the whole mark is drawn in stripes, and the V still reads as a gap. Stripes have not yet grown beyond the outline. This lasts about 5–7 frames.
- f137–144: stripes grow along their length beyond the outline. Strands nearer the gold line are longer, so the silhouette is a diagonal lozenge.
- f145–149: strands are added outward. In contact f149 the top-left and bottom-right corners are still black.
- f150–152: the frame is full.
- f144→f145 and the other row boundaries match in shape. I see no pop, stall or jump in f100–153 at thumbnail scale.
- I cannot judge sharpness between frames at this size.

INFERRED
- The sequence follows the intent. The weak point is time: the "drawn in stripes" state (about f130–136) may be too short to register. Check at normal speed.

## 2. f150–226: the turn to vertical and back

OBSERVED
- Turn out: the tilt grows from about f153–157 and reaches vertical at about f181. Thumbnail estimates of tilt from vertical: about 34° at f157, 25° at f168, 8° at f175, 2° at f180. So there is visible ease-in and ease-out.
- Upright: f181–194, about 14 frames (0.55 s). In motion.png, frame-to-frame change falls near zero only around f189–193.
- Turn back: it starts at f195 and approaches the original slant around f216–223. That is about 28 frames out and 28 back, roughly symmetric.
- No dark corners appear during the turn (f153–227). The first dark corner is f228, which belongs to the gather.
- Main defect: the strand spacing is not constant.
  - contact.png f186 (vertical) has about 28 strands across 320 px, about 11.5 px apart.
  - contact.png f149 and f223 (slanted) have about 14–15 strands crossing the bottom edge, about 22 px apart horizontally. That is about 18–19 px measured at right angles to the strands.
  - So the wall is roughly 1.6x denser upright than slanted. In strip rows f157–168, f169–180 and f181–192 the density visibly increases as the strands near vertical. In f195–216 it decreases again.
  - A rigid wall turned from about 56° to 90° would change the horizontal crossing spacing by only about 1.2x. The measured right-angle spacing should not change at all.
- The gold strand's horizontal position at mid-height reads about 167 (f112), 175 (f149), 174 (f186) and 183 (f223) px out of 320. This is ±5 px reading error, so a slow sideways drift is possible but not proven.
- f169–171: in the thumbnails, the brightest strand looked as if it sat left of where it is in f168 and f172. This is very low confidence, and it may be an orange strand misread as gold.
- motion.png: frame change sits flat at about 0.08 through both turns (f160–184 and f200–223) and is hatched there. Mean luma is flat at about 0.09 from f153 to f223, so the whole wall does not pump in brightness.
- The darker-looking thumbnails at f153–156 and f211–216 are probably moiré from downscaling, not a real dimming.

INFERRED
- The strands do not turn as one rigid wall. Either each strand pivots about its own anchor, or the spacing is recalculated per angle, so strands crowd together upright and spread out slanted. To fill the frame, strands must then enter and leave at the sides, which goes against "nothing slides sideways".
- The flat 0.08 plateau is the pixel-difference measure saturating on fine stripes. It says nothing about ease. Judge pace on review.mp4.
- Strobing risk (inference, check at normal speed): at peak turn speed, strands near the frame corners may move close to half a strand spacing per frame. Spacing is tightest upright. They could appear to crawl backwards or shimmer, especially as single-pixel lines at 320 px with no blur.
- The upright moment (about 0.5 s, with about 0.2 s truly still) is probably long enough to register and not too long. This must be confirmed at normal speed.

Severity: weakens, and blocks the "turns as one rigid wall" intent.
Smallest test: on f150, f170, f186, f205 and f223, sample one horizontal row. Measure strand spacing × sin(strand angle). A rigid wall gives the same value within ±1 px. Log the gold strand's angle and mid-height x on the same frames.

## 3. Wall colour, f150–226

OBSERVED
- The left of the frame stays red and the right stays orange through the whole turn. At the slant each strand shifts colour along its length. Upright (f181–194, contact f186) each strand is one colour. So the colours stay where they are while the strands turn through them, as intended.
- Contact f186 reads as about 8 red strands on the left and a short red-orange run around the gold strand. The right half (about 12 strands) is close to one flat orange.
- The leftmost strands are a medium red, not a deep red. The vermilion middle is narrow.
- Contact f149 and f223 give the same impression: a red zone and an orange zone, with the change near the centre.

INFERRED
- The ramp is not linear, or its end colours are clipped. It reads as two tones with a seam, not an even red→vermilion→orange spread. This fits the brief's listed measured fail PLAN-SPECTRUM-COVER.
- I could not see a seam in the wall itself, so I cannot confirm PLAN-COMB-SEAM at this scale.

Severity: weakens.
Test: on f186, sample the hue of each strand and plot it against x. Look for linearity and for the end values.

## 4. Gather, f222–246, and the gold line's continuity

OBSERVED
- f222–227: full slanted wall.
- f228: a black wedge opens in the top-left corner. The bottom-right corner is barely or not yet dark, so for 1–2 frames one side leads.
- f230–232: black corners top-left and bottom-right, leaving a diagonal band.
- f233–236: the band narrows. f237–238: 2–3 strands either side of the gold one.
- f239: the gold strand is alone, and stays alone until f247 (about 9 frames).
- Removal goes from "many" to "fewer each frame" and is roughly symmetric after f230.
- The angle of the gold strand/line is consistent in contact.png: about 55–56° at f112, f149 and f223. It is the same element from its birth along the slash (f107–109) to the end of the wall.
- Possible discontinuity (low confidence, must be measured): in the thumbnails, the lone line at f239–f240 seems shallower or further right than at f241–f247. Its top end is near the right edge of the frame in f239–240, but about three-quarters across in f241–247. If this is real, the hero line jumps at f240→f241, just before the cut.
- "Brightening as the cut lands": no brightening shows in f239–246. Mean luma is at its minimum around f243–246. The big brightening comes after the cut.

Severity: the gather is fine, polish only. The possible f240→f241 jump would block if confirmed.
Test: log the line's angle and mid-height x for each frame f230–f248.

## 5. The cut f246→f247 and the rest of the piece

OBSERVED

**f246→f247.** The line is identical in place and angle across the cut. It works as a match, and the cut itself is invisible.

**f247→f256.**
- f248: in one frame a slab about a third of its final width appears over the line. It is full width by about f252.
- The slab's long edges sit at about 40° (contact f260). The line is at about 55°.
- f248–254: the original thin line pokes out of the slab's lower-left end as a tail down to the bottom of the frame.
- motion.png: mean luma jumps from about 0.02 (f244) to 0.148 (about f256), the brightest frames of the film. There is a frame-change spike around f252–255.

**f253–272.** The camera pulls back. Red beams rise from the lower left (f258–272) and orange beams descend from the upper right (f261–272), as intended. f273–279: the faces' top edges are ragged and comb-like, and clean by about f280.

**f289–295.** The keystone turns to colour, bottom to top.

**f296–300.** The cut lights edge first. In f297 the V is filled with a flat mid-grey (contact f297) before going white at f298–300. This fits the brief's listed measured fail PLAN-CUT-GREY-A.

**f335–341.** The glint shows as a soft white/pink bloom at the top-left corner of the mark, extending outside the mark's outline (contact f334). This fits PLAN-GLINT-SPILL. I could not see the lower-cut glint in the thumbnails; check at normal speed.

**f301–325, letters in.** MICAF arrives letter by letter from f301. STUDIOS starts at f303–304 while MICAF is still arriving, as intended. Arrival takes about 24 frames.

**f379–387, exit.**
- Letters leave in reverse order (the final S first), in about 9 frames, roughly 2.5x faster than they arrived.
- Faces wipe f380–385, in about 5 frames. Their arrival sweep (f46–72) took about 26 frames.
- The wipe appears to open from the central diagonal outward to the lower-left and upper-right; the last orange speck is at top right in f385. The arrival sweep went left to right.
- The faces are gone (f384) while the red "M" and "S" fragments still float beside the bare white V (f385–386). So letters and faces overlap, instead of letters going first and then faces.

**f386–400.**
- The lower cut fades (f386–388).
- The V closes to a hairline (f389–393), which shortens without growing (f393–396). f394 has a warm tint compared with f393's white.
- The spark flares at f397–398 and is gone by f401. Black from f401 to f408.

**Opening.**
- f13–24: the spark grows into a hairline. f19 has a pinkish tint.
- f25→f27: hairline to full V in 2 frames, which reads as a snap rather than a widening.
- f46: the red sweep starts as a bar detached from the V. That is acceptable.

**Pan kick.** motion.png shows an isolated pan-speed spike near f301 that I cannot see in the strips. The brief lists a VID-PAN-KICK warning. Check at normal speed whether the lock-up kicks. The large pan-speed spike at f398–405 is on near-black frames and is probably the spark, not a camera move.

INFERRED
- After the cut, the slab is a separate object faded in over the line. The line does not itself widen. That causes the pop, the angle mismatch and the leftover tail. Together with the 7x luma jump, it will likely read as a flash-cut, not a strand widening into the keystone. Severity: weakens, possibly blocks.
- The exit is compressed: letters, faces, lower cut and upper cut all happen within about 1 s, with letters and faces overlapping. It reads rushed next to the deliberate build. Severity: weakens.
- The grey V at f297 and the glint spill look cheap at any resolution. Severity: polish to weakens.

## Against the stated intent

**Shown:**
- dark frame, spark, hairline, second lower cut
- left-to-right face fill
- the cut clearing from its centre to a thin edge
- the gold line born along the slash, running to both edges and alone for a moment
- stripes forming in the mark with the V as a gap, then growing into a full wall
- the turn to vertical and back with a short upright rest
- colours fixed in screen space
- the gather to a single gold line
- the match cut
- keystone of light, beams building the left and right pieces, keystone colour bottom to top
- cut lit edge first; letters overlapping in arrival and leaving in reverse
- hairline back to a spark and fade to black

**Not shown or contradicted:**
- The wall is not evenly spaced and rigid while it turns; spacing changes about 1.6x.
- The colour is not an even red→vermilion→orange spread.
- The gold line does not brighten as the cut lands.
- The strand does not widen into the keystone; a slab pops in at a different angle and leaves a tail.
- The cut does not light white cleanly (grey frame at f297).
- The glint spills outside the mark.
- The faces do not visibly wipe "the way they came", and they finish before the letters.

**Must be checked at normal speed:**
- camera push accelerating; drift slowing to almost still during the turn
- pace and evenness of the turn both ways
- whether the upright moment registers
- backward crawl or shimmer of the strands
- the pulses of light along the strands
- whether the "drawn in stripes" moment registers
- the f301 pan kick
- the post-cut flash
- sound (not in the strips)

## 6. Ranked problems

1. **f153–223: the wall does not turn as one rigid wall.** Strand spacing tightens about 1.6x upright (contact f186) compared with slanted (f149/f223), then loosens again. The centrepiece reads as strands re-spacing and sliding, not a wall turning about the gold strand. Medium-high confidence.
2. **f247–256: the post-cut keystone pops on.** About a third of its width appears in one frame (f248), at a different angle from the line (about 40° against 55°). The old hairline sticks out as a tail (f248–254), and mean luma jumps about 7x by f256. Continuity holds through the cut and breaks one frame later.
3. **f379–387: the exit is rushed and out of order.** Letters leave about 2.5x faster than they came. Faces wipe in about 5 frames from the centre diagonal outward, not mirroring the left-to-right entry. Red letter fragments hang beside the bare V after the faces are gone (f385–386).

Next, below the top three:
- the colour ramp reads as two tones (f150–226)
- possible gold-line jump at f240→f241 (unverified, measure it)
- grey V at f297
- glint spill at f335–341

## Most important single problem

From f153 to f223 the strands crowd together as they stand upright and spread apart on the way back, so the wall's turn reads as re-spacing strands rather than one evenly spaced wall turning about the gold strand.
