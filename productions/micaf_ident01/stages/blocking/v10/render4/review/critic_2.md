<!-- zero-context critic 4 (agent a4b04c476bfb40950) on v10 render 4, given only CRITIC_BRIEF.md and its images; report saved verbatim below. Critic notes are evidence, never approval. -->

MICAF ident 01, blocking v10 (320x180): zero-context critique

What I looked at: CRITIC_BRIEF.md, strips/strip_01–04.png (every frame, f1–f360), onion.png, motion.png and contact.png in /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v10/review/. I opened nothing else and played no video.

Resolution limit: each strip cell is about 160x90 and the mark is about 45–55 px wide in it. Edges 1 px wide, changes in sharpness and the order of letters cannot be seen at that size. Where that limits a judgement I say so. Positions given as fractions of frame width (W) are estimated by eye, about ±0.02 W.

---

## 1. f100–112: the mark turning into lines

OBSERVED
- f97–f102: The mark is solid, red to orange, with a white V and slashes. A soft white bloom sits above the top of the V and spills past the mark's top edge. The mark barely changes over these 6 frames (slow push only).
- f102→f103: A dark core appears inside the white V.
- f103→f104: This is the biggest single-frame change in the window. The V goes from mostly white to mostly dark. At f104 the dark area looks rounded, like a blob, and seems to reach below the V toward the slash, past the V's straight edges. I cannot tell at this size whether that is a real shape error or a thumbnail artefact.
- f105–f106: The V is black with a thin bright outline. So the cut's white clears in about 3 frames (f103–f105).
- f107: A thin gold diagonal line is first clearly visible, crossing the mark right of centre and only just reaching past its outline. It is already thin. I see no wider band of face narrowing into it.
- f108–f110: The line extends both ways. It reaches the frame edges by about f110, so it takes about 4 frames to run out.
- f109–f112: The white outline is mostly gone. A reddish-bright smear sits near the lower slash in f110–f112, probably the edges taking on red and orange. The mark reads as a solid "M" (red left, orange right, black V notch) with the gold line across it. The line is alone for about 3 frames (f110–f112).
- f106→f114: The thin edges fading are not resolvable in the strips. I can neither confirm nor rule out a pop, a flicker or a change of sharpness there. The only change I can see is the outline dimming somewhere in f107–f109.
- motion.png: Frame-to-frame change starts to rise at about f104, with small wiggles around f106–f115 before the steep climb from about f118. Mean luma dips briefly at about f114–f116.

INFERRED
- The cut clears in about 3 frames, so at speed f103–f105 will probably read as a blink rather than a widening clear.
- The gold line is thin from its first visible frame (f107), so it reads as drawn over the mark rather than "narrowing out of the mark's face".

Severity: weakens.

Smallest test: full-res f100–f114, each 4x nearest-neighbour crop of the mark beside the next frame, plus absolute-difference images. Look for a spike at f103/f104, for the blob shape at f104, and for any one-frame step in edge alpha or blur in f106–f114.

## 2. f110–134: does the mark become strands?

OBSERVED
- f113: Hatching appears in part of the mark (right/orange side, near the gold line). The left red face is still solid.
- f114: Most of the mark is hatched; the upper-left red corner is still solid.
- f115–f116: The whole mark is fine diagonal hatching, about 12–15 strands across the mark. It is clearly darker and less red/orange-split than the solid mark at f112, which matches the mean-luma dip near f115.
  - At f116 a darker notch at the top centre may be the V.
  - The slashes cannot be seen as gaps.
- f117: Strands already extend beyond the mark's outline along their length.
- f117–f128: The striped area grows as a lozenge centred on the gold line. Its edge is ragged and stair-stepped: strands nearer the gold line are longer.
- f129–f130: The wall fills the frame.
- f130–f132: These look darker and muddier than f133 onward. This may be thumbnail averaging of fine strands.

INFERRED
- In f113–f115 the change from solid to hatched is a hard front moving across the mark. It reads as a wipe that swaps in a hatched copy laid over or replacing the mark. It does not read as the faces themselves narrowing into strands.
- The "mark drawn in stripes" state lasts only about 2 frames (f115–f116). At 24 fps it probably will not register as an image.
- Pause or stall: none in f110–f134. The growth is continuous. The only "alone" moment (f110–f112, 0.125 s) is too short to read as a pause. The real holds come before and after: the static mark at f73–f102 (about 1.25 s) and the near-identical wall at f133–f180 (about 2 s).

Severity: blocks, against the intent of this beat. Whether 2–4 frames register needs normal speed.

Smallest test:
- Step through f112–f117 at full res. Check whether each face's strands come from that face's own area and colour (narrowing in place) or whether a hatch texture is revealed behind a moving matte.
- Measure mean face luma f110–f118 to size the dip.

## 3. f130–198: the wall, sliding, and gathering to one line

OBSERVED
- Contact f132 and f164: The strands look parallel, at one slant (about 54° from horizontal) and evenly spaced. The gold line is parallel to them.
  - Colour reads as two-tone (red left of the gold line, orange right) more than a graded deep red → vermilion → orange. No distinct vermilion middle is visible at this size.
- f133–f180: The thumbnails are almost identical. No pulses along the strands are visible.
- motion.png:
  - Global pan speed is about 0 through f130–f198.
  - Frame-to-frame change peaks near f133 and decays smoothly to about f185. That shape fits "drifting in, slower and slower".
  - Mean luma falls steadily from about f129 to about f185.
- f181–f192: Strands go out from the outer edges inward. Black opens at the lower-left and upper-right corners at f183, which looks roughly symmetric. Many go per frame at first (f181–f185), then fewer (f186–f191). A faint red strand is still beside the gold line at f191. Gold alone from f192.
- Same line? The gold line is present in every frame from f107 to f199 with no visible break. Its screen position does drift, by my eye. The x where it meets the bottom and top edges:

| Frame | Bottom edge | Top edge |
|---|---|---|
| f110 | ~0.32 W | ~0.67 W |
| f132 | ~0.34 W | ~0.73 W |
| f164 | ~0.37 W | ~0.75 W |
| f193–f199 | ~0.37–0.38 W | ~0.76–0.77 W |

So the line shifts right by roughly 0.04–0.06 W (about 13–19 px at 320) between f110 and f199, and gradually.

INFERRED
- The line passes about 0.05 W from frame centre. A centred push-in of this size should move it well under 0.01 W, so the shift points to a slow lateral camera move or a slide.
- About 0.2 px per frame is far below what the pan-speed graph can show (about 1.5 %W/s on a 0–106 axis). The "pan ≈ 0" reading therefore does not rule it out.
- The high frame change during the "static" wall could be fine strands under a push crawling or shimmering at 320 px, or the pulses. Crawl would read as sideways sliding.
- All of this has to be checked at normal speed.

Severity:
- Drift: weakens if confirmed.
- Crawl or shimmer: unknown.
- Missing pulses and the two-tone spectrum: polish at blocking.

Smallest test:
- Track the gold line's intercepts with the top and bottom edges on every frame f104–f199. Fit offset and angle against frame number.
- Do the same for 3 strands at f130–f180 to check for sliding.

## 4. The cut f198→f199 and the rest of the piece

OBSERVED

The cut and the keystone:
- f198 and f199 look identical: same gold line, position and thickness. The cut cannot be seen.
- f199→f200: The line jumps in one frame into a wide pale-yellow slanted shape (roughly half its eventual width), with the rest of the line as a tail to the bottom edge.
  - motion.png: mean luma goes from near-black at about f199 to the brightest values of the film over f200–f208, and frame change spikes there.
- f200–f204: The shape keeps widening and runs off the top edge.
- f205 onward: The pull-back brings the shape fully into frame. The tail is gone by about f206.

Opening, f13–f96:
- f13–f25: The spark grows smoothly into a hairline, extending up and to the right.
- f19: The glow looks pink or magenta, unlike f18 and f20. This is a possible one-frame colour flicker; verify at full res.
- f25→f27: The hairline becomes the full V in about 2 frames, then the lower slash appears at f27–f29. The motion.png frame-change trace is jagged with several small spikes over f15–f35.
- f46–f72: The face fill is a left-to-right wipe. It starts as a thin red bar detached from the V (f46–f52). The block is complete by about f72.
- f73–f116: The mark grows about 18% (about 44 px → 52 px in the thumbnails), speeding up only slightly. It does not read as a strong push toward the cut.

Rebuild, f209–f240:
- f209–f228: The "beams" are scattered short red streaks rising from the lower left and orange streaks from the upper right. They read as shards or spray, not coherent beams.
- f223–f234: The left and right pieces assemble with frayed, streaky edges. In contact f229 the left piece's top-left is hairy and the right piece's left side is streaked. They become clean only at about f235.
- motion.png: Pan speed oscillates in a sawtooth over about f208–f235, and there is an isolated spike near f253. I see no matching jump of the mark in the strips.

Lock-up, f241–f330:
- f241–f247: The keystone turns to colour. At f246–f247 the mark is a solid "M" with a black V.
- f248–f250: The cut lights as a white outline (f248), then a flat grey fill (f249), then white (f250). The grey frame reads as a plain opacity fade rather than "edge first".
- f253–f276: Letters arrive one by one; STUDIOS's S appears at about f256 while MICAF is still arriving (as intended).
- f277–f330: Static lock-up for about 2.25 s.
- f287–f292: A white glint blooms at the top of the V and appears to extend above the mark's top edge. The brief's plan QC lists PLAN-GLINT-SPILL as failing. A glint on the lower cut is not visible.

Mark colour continuity:
- The opening mark (contact f66, f99) is deeper crimson to dull brown-orange.
- The lock-up mark (f262, f295, f327) is brighter red to bright orange.
- At contact size they read as two differently graded marks.

Outro, f331–f352:
- About 22 frames (0.9 s) for everything: letters out, right face wiping toward the upper right (f331–f335), left face (f335–f338), cut alone (f339–f342), closing to a hairline (f343–f348), spark (f349–f352), black from f353.
- The letters leave over about 8 frames. I cannot verify the reverse order at this size. Remnants such as "MI/ST" are still there at f337–f338 after the faces around them are gone.
- The hairline shortens toward its lower-left end and the spark sits at that point. It does not grow (as intended).
- The end spark sits about 0.06 H higher on screen than the opening spark (f13). The lock-up is framed higher, so this is probably fine.

onion.png: Dominated by the wall, a dark central block and a ghosted STUDIOS. No arcs can be read from it.

INFERRED
- Because f198 and f199 are identical, the eye will place the "cut" at the f200 pop and flash, not at f199. Whether that lands as an intentional hit or as a jump depends on sound and speed.
- The streaky pieces and shard-like beams are the parts that look cheapest next to the crisp opening and lock-up.
- The difference in mark colour is probably a lighting or exposure difference between the two halves.
- The outro is very compressed against the long holds.

Severity:
- f199→f200 pop: weakens. Needs normal speed with audio.
- Shards and frayed pieces: weakens.
- Mark colour mismatch: weakens (brand continuity).
- Glint spill: weakens.
- f19 colour frame and f249 grey frame: polish.
- Outro compression: weakens. Needs normal speed.

Smallest tests:
- Width of the gold shape and mean luma, frame by frame, f196–f206.
- Mean RGB of the left and right faces at f96 vs f300 over the same mark areas.
- Full-res f286–f293 with the mark's outline drawn over them, to check the glint stays inside.
- Full-res f330–f340, read letter by letter, to confirm the exit order.

---

## Against the stated intent

Shown in the frames:
- Dark frame, spark and hairline (f1–f25).
- Second, lower cut a moment later (f27–f29).
- Left-to-right face fill (f46–f72).
- White clearing to a lit edge (f103–f106).
- Gold line running to both edges (f107–f110).
- Strands growing outward from the gold line into a full wall (f117–f130).
- Parallel, one-slant wall (f130–f180).
- Collapse from both sides inward, many then fewer (f181–f192).
- Single gold strand (f192–f199).
- Pull-back rebuild with red from the lower left and orange from the upper right (f209–f235).
- Keystone to colour, then cut to white (f241–f250).
- Overlapping letter arrival (f253–f276).
- Hairline running down to the spark without growing, then black (f343–f353).

Not shown, or weak:
- "Narrows out of the mark's face" (f107): the line is already thin.
- "Band by band, the mark's faces narrow into strands" and "for a moment the mark is drawn in stripes, V and slashes as gaps": about 4 frames of wipe and about 2 frames of the striped mark; the slashes cannot be seen as gaps.
- Accelerating push toward the cut: mild.
- Graded spectrum with a vermilion middle: reads as two-tone.
- Faint pulses along the strands: not visible.
- "Nothing slides": a possible slow drift of the gold line, about 0.04–0.06 W.
- Strand "widens" into the keystone: mostly a one-frame pop at f200.
- "Beams" of light: they look like shards.
- Glint "with no glow spilling outside": appears to spill at f287–f292.
- Reverse letter order: not verifiable.

Must be judged at normal speed: whether f103–f105 and f113–f116 register at all; the f199→f200 hit with sound; crawl or shimmer of the wall; pulses; whether the camera push and pull feel accelerating or decelerating; jitter during the rebuild (pan oscillation f208–f235, spike near f253); legibility of the outro.

## Ranked problems

1. **f103–f117: the central idea goes by too fast, and as a swap.** The cut clears in about 3 frames. The gold line appears already thin, so it looks drawn on rather than drawn out of the face, and it is alone for about 3 frames. The faces become strands through a hard-edged hatch wipe in about 4 frames, with a drop in brightness. The "mark in stripes" state lasts about 2 frames. Meanwhile the static mark holds about 1.25 s before and the wall about 2 s after. (blocks)
2. **f199→f200: the hinge is a pop.** The cut at f198/f199 cannot be seen (identical frames). The strand jumps in one frame into a wide shape, with the biggest brightness jump in the film. The audience will feel a pop where the intent asks for a widening. (weakens; check at speed with sound)
3. **f209–f235: the rebuild looks cheap and the colour does not match.** Beams read as scattered shards. The pieces sit with frayed, streaky edges for about 10 frames. The rebuilt lock-up mark is graded brighter and more orange than the opening mark (f99 vs f295). Pan-speed oscillation over this window needs a jitter check at speed. (weakens)

Also worth tracking: the possible slow rightward drift of the gold line from f110 to f199 (measure it), glint spill at f287–f292, and the compressed outro at f331–f352.

## Most important single problem

The transformation the piece exists for, mark into strands at f103–f117, happens in about half a second as a hatch wipe over a mark whose gold line looks drawn on top. It will read as the mark being replaced, not as the mark becoming the wall.