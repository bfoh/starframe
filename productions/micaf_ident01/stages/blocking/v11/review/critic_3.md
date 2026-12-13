# Critic 9 (zero-context), blocking v11 render 2, 3 Dec 2026
Saved verbatim. It read only `CRITIC_BRIEF.md` and the images it points to (render 2's pack). Its notes are evidence,
not approval; recorded with `gate.py record-critic`. My measurements of its claims are in `critic_checks.md`.

---

ZERO-CONTEXT CRITIC REPORT: MICAF ident 01, blocking v11 render 2 (320x180)
I read only CRITIC_BRIEF.md, strips/strip_01–05.png, contact.png, motion.png and onion.png in /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v11/review/.

How sure I can be: the strip thumbnails are about 160 px wide, so strands 1–2 px wide are close to what I can resolve. For the wall, the only full-size (320 px) frames I have are the contact frames f149, f186 and f223. Strand counts and sub-degree angles are estimates. Anything I place below about 10 px or about 3° needs a pixel measurement to confirm. I cannot judge speed, shimmer, pulses or the feel of the cut from stills, and I say so where it matters.

---------------------------------------------------------------
1. OBSERVED
---------------------------------------------------------------

Q1. Wall colour across the frame, f150–226
- f186 (full-size contact frame, strands upright): from about 0–20% of the width, crimson red. From about 20–45%, red moving to vermilion. From about 45% onward, orange. From the gold strand (about 54%) to the right edge, every strand looks like the same flat orange, with no visible progression across nearly half the frame. The leftmost strands are a mid crimson, about the mark's own red, not noticeably deeper.
- f223 (full-size contact frame, slanted, read at mid-height): about 0–25% red (deepest in the top-left corner), about 25–50% vermilion, and about 50–100% orange. The right roughly 40% again reads as one flat orange.
- f166 (half-size strip, low confidence): about 0–30% red, about 30–50% vermilion, about 50–100% orange, and the right half again looks uniform.
- The colour does not change evenly from edge to edge. All of the gradient sits in the left half, and the right half is a single orange. The frame reads as two zones, a graded red half and a flat orange half, meeting near the gold strand. It does not read as many separate bands.
- I cannot tell at this size whether a slanted strand changes colour along its own length. The intent needs it to, because the colours are meant to stay fixed across the frame while the strands turn through them.
- Severity: blocks this beat's stated intent, if a measurement confirms it.
- Test: at full resolution, take the mean hue of strand pixels only, in ten vertical columns of 10% each, at f166, f186 and f223. Also sample hue along one slanted strand at f223. The intent needs a hue curve that rises steadily from left to right with no flat stretch.

Q2. The wall gathering to the gold line, f222–246
- f222–227: the wall is still complete.
- f228: a black triangle opens in the top-left corner.
- f229: black also opens at the bottom-right corner. These two corners are where the strands farthest from the gold strand sit, so this fits "outer edges inward".
- f230–236: the remaining strands form a slanted band parallel to the gold strand, and it narrows from both sides. Up to about f235 the band looks roughly centred on the gold strand. At the bottom edge it runs about 0.17–0.64 of the width, against gold at about 0.37. At the top it runs about 0.58–0.98, against gold at about 0.77.
- Approximate strand counts, low confidence: f230 more than 20 (too many to count); f233 about 10–12; f235 about 7; f236 about 5; f237 about 3; f238 2; f239 1 (gold only).
- f237–238: the extra strand or strands next to gold seem to sit on the right/lower (orange) side. In f238 I see gold plus one strand on its right. If that is right, the left side finishes about one frame before the right, so the two sides are not alike in the last frames. I am at the limit of resolution here.
- f233–238: in the thumbnails the gold strand is hard to tell apart from its neighbours. It reads as gold again only once it is alone at f239.
- The whole clear-out takes about 11–12 frames (f228–239, about 0.5 s). I cannot tell from the strips whether it goes "many at first, fewer each frame".
- f239–247: the single gold strand stays in place, running from the bottom edge (about 0.37) to the top edge (about 0.77). I see no brightening at this size; check at normal speed.
- Severity: weakens (low confidence on the asymmetry).
- Test: from f226 to f240, count strand crossings left and right of the gold strand along the line through its midpoint, perpendicular to the strands, on every frame.

Q3. Does the wall turn and return as one rigid, evenly spaced wall? f150–226
- No single-frame jump and no doubling is visible in the strips.
- The spacing fits a rigid wall. At f186 (upright) the horizontal spacing is about 10–11 px, about 30 strands across. At f149 (about 54°) it is about 13 px, which is what tilting the same spacing would give.
- Dark corners: f150–151 still have small unfilled corners while the wall completes. From f152 to f227 I see none. At f228 the top-left corner goes black, which belongs to the clear-out above.
- Pace of the turn (strip estimates, low to medium confidence):
  - f149–157: about 4° of turn as the wall completes.
  - f157–168: about 1° per frame.
  - f169–181: about 1.5° per frame.
  - Easing into upright: about f181–189.
  - Upright hold: about f185–197 (about 0.5 s).
  - Most of the turn back happens in f197–205. After that, f205–228 look almost unchanged in the strips.
  - Yet the f223 contact frame is visibly steeper (about 60–63°) than f149 (about 54°) and f239 (about 54°). So the return is not finished at f223 and finishes at or just before the clear-out starts at f228, with no rest on the slant.
- Gold strand position at mid-height:
  - f149 contact: about 0.56 of the width.
  - f182–196 strips: about 0.54, steady through the hold.
  - f223 contact: about 0.62.
  - f239: about 0.575.
  - That suggests a sideways shift of about 6% of the width (about 20 px) during the turn back. This is at the limit of what I can measure by eye.
- motion.png: frame-to-frame change sits flat at its maximum (about 0.085) during both turns (about f160–184 and f199–224). Pan speed is hatched (not reliable) over those same frames.
- In the thumbnails the strands' brightness beats from frame to frame (f205–209 bright, f210–216 dark, f217–221 bright, f222–228 dark). Mean luma is smooth over the same frames, so this is probably downscaling moiré and not a real flicker. Whether the 1–2 px strands crawl or shimmer while rotating at 320x180 must be checked at normal speed.
- I cannot see the "faint pulses of light along the strands" at this size.
- Severity: weakens.
- Test: for f145–247, fit a line to the gold pixels on every frame and plot (a) its angle and (b) its x at mid-height. The intent needs (a) to rise and fall at an even rate with matching eases, (b) to stay constant, and a held slant before f228.

Q4. Other problems in f100–260
- f97–102: the white V blooms well above the mark's top edge. This is acceptable given the intent's self-lit mark; noted only.
- f103–106: the V's white clears as a black, roughly rounded blob that grows inside it, like a bite or a punched hole. It does not look like a clean clear from the centre outward following the V's sharp geometry. Polish; half-size, low to medium confidence.
- f109–112 (contact f112): the cut edges turning red appear as loose red sticks lying across the face beside the gold line. They read as extra stripes or debris, not as the cut's edges taking on colour. Polish.
- f121–132: the orange area right of the gold line breaks into stripes first, from about f121. The red block on the left stays solid until about f127 and then stripes from its right side. My inference is that this follows from the red block being farther from the gold line, but on screen it reads one-sided, not "band by band outward" on both sides. Polish.
- f137–148: the wall unfolds with a ragged, stepped outline. This is acceptable for strands growing along their length.
- f247→f248: the strand stays exactly in place and the framing does not change, so the "Cut." in the intent is not visible in the frames. Whether it reads as a match cut or as no cut at all must be judged at normal speed.
- f248–252: the strand widens into the keystone from its top-right end first. At f248 the wide part is at the top and the thin line is still at the bottom. The strand does not widen evenly along its length.
- f249–253: a thin tail of the original gold line sticks out below the keystone's lower end. Weakens.
- f248–253: mean luma jumps from about 0.03 to 0.148 in about 4 frames, and the keystone fills a large part of the frame as a flat pale-yellow slab. Check at normal speed whether this reads as a flash.

Elsewhere in the piece (relevant to Q5):
- f258–272: the red "beams" from lower left and the orange ones from upper right show up as many scattered short dashes, like confetti or sparks. They do not read as beams building a piece. At the same time the camera pulls back hard: the keystone shrinks from about 60% of the frame width to about 20% between f259 and f276. motion.png shows the change hump and a pan ripple in this window.
- f273–283: the left red piece lands with a serrated, comb-like top edge, and the right piece is ragged. The edges are clean only by about f284. Weakens and looks cheap.
- f297 (contact frame): the V lights as a flat mid-grey fill with white edges before it turns white at f298. It reads as a grey surface, not as light. Polish or weakens; check at normal speed.
- f334–340 (contact f334): the glint at the V's top-left corner throws a red-orange halo outside the mark's outline. Polish.
- f349–372: in the thumbnails I see no glint along the lower cut. It may be too small at this size; check at normal speed.
- f385–387: red letter pieces ("M", "S") and an orange corner of the right face are still on screen after most of the faces are gone. The intent orders letters out, then faces. Weakens; medium-low confidence.
- f19: a single pinkish-magenta frame on the hairline among white frames.
- f25–27: the hairline becomes the full V in about 2 frames. Both need a normal-speed check for pops.
- motion.png: there is a global-pan spike at about f300 with no camera move visible in the strips; check at normal speed for a jolt. The large pan spike at about f392–400 is the closing hairline running down, which is intended, but check its speed.

onion.png: the full-frame wall dominates it, and there is an opaque black block over the mark. It gives no usable arc or spacing information for f100–260.

---------------------------------------------------------------
2. INFERRED (my reading of causes, not verified)
---------------------------------------------------------------
- Colour: the red-to-orange ramp probably spans a range narrower than the frame (for example the mark's or the wall's central width) and clamps to orange beyond it. Another possibility is that the ramp's end stops are too close together in the orange half. Either would give the flat right half.
- Turn: the rotation probably uses eased curves whose speed is not constant, with the return front-loaded. The return's ending overlaps the start of the clear-out. The gold strand's sideways shift suggests the pivot is not on the gold strand at screen mid-height, or the camera's drift-in is not centred on the pivot.
- Clear-out asymmetry: strands are probably removed by distance from a centre that is offset slightly from the gold strand, or by strand index, which leaves one extra strand on one side.
- Keystone tail: the gold line element is probably not hidden when the keystone starts. The one-ended widening suggests a wipe or scale from one end.
- Beams and comb edge: many short beam segments with spread-out start times, and beam ends that are not trimmed to the piece's outline when they land.
- Grey V: a linear fade-in over about 2 frames, which displays as a mid-grey frame.

---------------------------------------------------------------
3. AGAINST THE STATED INTENT
---------------------------------------------------------------
What the frames do show:
- Spark, then hairline, then a V cut, then a lower cut (f13–30).
- A left-to-right face sweep (f46–72).
- A white V that clears to a thin edge (f103–108).
- A gold line along the slash's slant that reaches the frame edges (f109–116) and is alone for a moment (about f116–120).
- Striped mark with the V and slashes as gaps (about f131–136).
- The wall unfolds to fill the frame (f137–152).
- The wall turns to upright, holds, and turns back (f158–about 226).
- The outer strands clear toward gold, starting at the farthest corners (f228–239).
- A lone gold strand from edge to edge (f239–247).
- The keystone, the build, the colour change bottom to top (f289–295), the letters arriving in staggered order (f301–324), the reverse outro, a hairline running down to a spark, and black.

What the frames do not show:
- Colour "changing evenly across the frame": the right half is flat orange (Q1).
- "Smoothly and at an even pace": the turn's speed varies, and the return is still unfinished at f223 (Q3).
- "Turns in place … nothing slides sideways": the gold strand may move about 6% of the width (Q3, needs measurement).
- "Both sides alike" in the last frames of the clear-out: possibly one strand late on the right (Q2, low confidence).
- The "Cut." at the lone strand is not visible (f247/248).
- "That strand widens": it widens from one end and leaves a tail (f248–253).
- "Beams of light … build the left/right piece": scattered dashes and a ragged landing (f258–283).
- "The cut lights white": one grey frame (f297).
- Letters out before faces: overlap (f385–387).

Must be judged at normal speed: strand shimmer during both turns, the light pulses, the gold strand brightening, whether f248 reads as a cut, how hard the pull-back is (f259–276), the f19 tint, the f25–27 widening, the about f300 pan spike, and the speed of the closing hairline (f392–396).

---------------------------------------------------------------
4. TOP THREE PROBLEMS IN THE WHOLE PIECE
---------------------------------------------------------------
1. f150–228: the colour of the wall, the largest and longest image in the film, does not change evenly. All the red-to-vermilion change happens in the left half, and from the gold strand to the right edge (about 54–100%) the wall is one flat orange, so it reads as two tones.
2. f248–283: the rebuild looks cheap and breaks continuity. The keystone grows from one end with a leftover tail of the gold line (f249–253). The "beams" read as scattered confetti dashes (f258–272), and the left piece lands with a comb-like ragged top (f273–283).
3. f158–239: the timing of the turn and the clear-out is uneven. The speed varies, the return is front-loaded and still about 6–9° short at f223, it runs straight into the clear-out at f228 with no rest, the gold strand may slide sideways, and the clear-out lasts only about 11 frames, possibly ending one-sided.

---------------------------------------------------------------
MOST IMPORTANT SINGLE PROBLEM
---------------------------------------------------------------
From f150 to f228 the wall's red-to-orange gradient sits entirely in the left half of the frame and the right half is one flat orange, so the frame-filling wall reads as two tones and not as the even edge-to-edge spectrum the intent describes. This needs a per-column hue measurement at full resolution to confirm.
