MICAF ident 01, Direction A "Light in the cut", blocking v05: zero-context critique

**What I looked at:** the four strips (360 frames, f1–360), `onion.png`, `motion.png` and `contact.png`, all in /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v05/review/. I read strip_04 first and worked back to strip_01, then went over strip_02 and the contact sheet a second time. I did not open anything else.

**A limit on what I can see:** each strip thumbnail is about 160x90 px. Fine detail can't be resolved at that size: the single red line, "edge first", the lower glint and the cut-clearing direction. I say so wherever it applies. My frame positions and angles are estimates read off the thumbnails, not measurements.

---

## Issues in film order (OBSERVED / INFERRED / severity / smallest test)

**1. f13–28: the spark, the hairline, and the cut widening in about 2 frames.** Severity: weakens.
- OBSERVED:
  - f1–12 are pure black.
  - f13–18: a dot left of centre stretches into a short dash.
  - f19: the dash has a pink/magenta halo for one frame. It is white again at f20.
  - f20–25: the hairline gets longer towards the upper right, with a soft glow. This phase lasts about 13 frames.
  - f26: a triangle grows out of the hairline's upper end.
  - f27: the full white V is open, with a dot below it.
  - f28: the lower slash is complete.
  - So the widening takes about 2 frames, and the lower cut lands 1–2 frames after the V.
- INFERRED: the widening is keyed as a near-step. The lower cut's delay is too short to read as its own beat. The f19 tint may be a colour ramp on the spark.
- Why it reads wrong (timing): the intent has two beats, "the cut widens from the hairline" and then a lower cut that "strikes a moment later". Here they merge into one event of about 3 frames, which will probably read as a pop rather than a tear.
- Test: look at f24–30 at full size, measure the V's width on each frame, then watch f13–45 at normal speed.

**2. f29–45: the white cut holds.** Severity: polish.
- OBSERVED: the white cut holds while a large bloom slowly shrinks (contact f34). On f31–32 the lower slash and part of the glow turn amber/yellow, and they are white again at f33.
- Test: look at the hue of the lower slash on f30–34.

**3. f46–72: the faces sweep in from left to right.** This matches the intent. Severity: polish.
- OBSERVED:
  - f46: a thin red bar appears at the mark's left edge, with black between it and the V.
  - It sweeps right, reaches the V at about f52–55, and finishes at about f72.
  - At contact f66 the leading edge on the right is ragged rather than a clean wipe.

**4. f61–~110: the push barely starts.** Severity: weakens.
- OBSERVED:
  - Block width on the thumbnails: about 44 px at f73, 45 at f84, 47 at f96, 49 at f108, 58 at f120, 94 at f132, and it fills the frame by f138.
  - In motion.png the frame-to-frame change is close to 0 from about f50 to f100.
  - f73–102 look almost identical.
- INFERRED: the push has a very strong ease-in. For about 1.5 s it moves below what an eye will notice, and then it gets violent from f120 to f145. This is probably the window the media freeze check is catching.
- Why it reads wrong: "accelerating" is the right kind of move, but the first 1.5 s will likely read as a held still rather than a push starting.
- Test: plot the block's width per frame from f61 to f145, then watch f61–145 at normal speed.

**5. f103–138: the cleared cut does not read as a window onto darkness.** Severity: blocks.
- OBSERVED:
  - f103–104: the white of the V clears in 2–3 frames. I can't tell whether it clears from the centre outward.
  - From f105 the V is two white rim lines, and the area between them reads red, like the face, not black.
  - For comparison: at the same thumbnail size, the V notch at f241–247 reads clearly black.
  - From f109, fine vertical lines appear inside the V. By f121–132 it is hatched with red/orange vertical strands.
  - I cannot see one single red line before the strands, and I cannot see strands splitting off group after group.
  - Contact f132: the rims are thin white strokes with round blob ends (at the end of the tail and at both ends of the lower slash). A white bloom spills above the block's top-left. The strands seem to start at, or just above, the block's top edge where the V is open.
- INFERRED: the window's background is not dark. Either the face colour or emission shows through the cut, or the strands are dense or bright enough to fill it. The rims look as if they were built as capsule strokes rather than as the cut's own edges. Because the V is open at the top, any strands that reach past the top edge are no longer framed by the window.
- Why it reads wrong (light, legibility): the central image of Direction A ("the cut becomes a window onto darkness… one thin red line… strands split out") reads as the logo with a hatched V, not as a dark opening with one line of light in it.
- Test: crop f106, f112 and f120 at full 320x180. Compare the mean brightness and hue inside the V with the face next to it and with the f244 notch. Then render f106 once with the strands hidden.

**6. f139–146: passing through the cut.** This reads mostly as intended. Severity: polish.
- OBSERVED:
  - The V opening grows to swallow the frame, and the rims leave off the bottom corners (f144–146).
  - Before that, at f139–143, flat red/orange face fills about 70% of the frame.
  - Mean luma peaks at about 0.33 around f139 and halves by f146.
- Must be checked at normal speed for a flash.

**7. f145–164: the burst's convergence point travels.** Severity: weakens if confirmed.
- OBSERVED:
  - f145–147: the point is at the top centre.
  - f148–150: it drifts left of centre, to roughly 30% of the frame width.
  - f151: it is near the centre.
  - f155–163: it moves down to the lower right.
  - f164: it leaves the frame.
  - Between f150 and f151 the point seems to jump about 15% of the frame width, where neighbouring frames move 2–5%.
- INFERRED: there is a kink or keyframe pop in the path. It does not run cleanly top → centre → lower right.
- Test: on every frame from f145 to f164, find the vanishing point from where the lines intersect, and plot its x and y.

**8. f164–189: the turn and the roll.** Severity: weakens.
- OBSERVED:
  - f164–168: the lines converge towards the lower right.
  - f169–171: the lines are parallel and horizontal, with no visible rotation for 3 frames.
  - f172 to about f182: they rotate, rising to the right, to roughly 35–40°.
  - About f182–189: the steps get smaller and the angle almost holds.
- INFERRED: "turning off the bundle" and "the roll" are two separate moves that meet at horizontal. The roll seems to start from near rest, while the intent asks for "quickly at first and slowing".
- Test: measure the dominant line angle on every frame from f160 to f192 and plot the angular velocity. Its peak should be at the start of the roll.

**9. f169–189: the colours across the wall.** Severity: polish/weakens.
- OBSERVED:
  - f169–180: red/vermilion at the top, amber/light orange at the bottom.
  - f181–189: red at the upper left, gold at the lower right, but red and gold bands alternate across the frame.
  - I cannot clearly see a deep red at one extreme or a pale gold at the other.
- Test: sample hue along a line at right angles to the strands on f185.

**10. f190–199: the strands go out, the single strand, the cut.** Severity: blocks (this is where the two halves of the film join).
- OBSERVED:
  - f190: the wall dims.
  - f191–192: a black triangle grows from the upper-left corner, so the strands go by a diagonal screen wipe rather than one by one, farthest first.
  - f193: the strands that remain are in a band from the lower-left corner. That is a different position and thickness from f192.
  - f194: 3–4 thin gold lines.
  - f195: one thick, tapered gold blade. It looks steeper than the wall's slant (roughly 50–55° against about 40°) and ends mid-frame.
  - f195–199: the blade does not move for 5 frames. It widens on f200–204.
  - Mean luma falls from about 0.32 (around f186) to near 0 (around f195) in about 9 frames.
  - motion.png flags events at about f194 and f199–201.
  - No frame before the change shows one strand alone.
- INFERRED: the strands leave by an area wipe. The cut comes before the count gets down to one, and the strand after the cut is a different object at its own angle.
- Why it reads wrong (continuity): "until a single gold strand is left. Cut. That strand widens" only works if the audience can follow one strand through the cut. Here there is nothing on the outgoing side to match, and the incoming strand starts with a dead hold.
- Test: count the lit strands on every frame from f186 to f195, and measure the strand angle on both sides of the cut.

**11. f205–240: the beams build the pieces.** Severity: weakens.
- OBSERVED:
  - The red beams start at the lower left at f210 and the orange ones at the upper right at f214.
  - f217–222: they read as dozens of short, scattered dashes spread over a quarter of the frame, not as beams.
  - f223–235: the left and right pieces are in place but frayed, with a torn left edge and streaks sticking out (contact f229). They are clean by about f236–240.
  - The pull-back moves mostly over f215–229 and comes to rest by about f241–253. That settle reads smooth on the strips.
- INFERRED: the face reveal is driven by the same broken-up streak material as the beams, so the faces arrive shredded rather than built.
- Camera B's QC failure (CAM-EASE-ENDS-START) does not show as a visible jolt on the strips. The intent wants the camera already moving here, so it must be judged at normal speed.
- Test: render f210–240 on every frame with the beams hidden, and check how clean the face edges are on each frame.

**12. f241–252: the keystone takes its colour, then the cut lights.** Severity: polish.
- OBSERVED:
  - f241–247: the keystone turns from cream light to orange from the bottom up, which matches the intent.
  - f241–247: before it lights, the mark reads as an "M" with a black V notch.
  - f248: thin white edges appear. f249–251: the cut is full white, with a heavy bloom that spills above the block. So "edge first" lasts about 1 frame.
  - At about f248 there is a pan-speed spike in motion.png, which matches the VID-PAN-KICK warning.
- Check at normal speed for a flash, and whether edge-first registers at all.

**13. f253–276: the type.** This matches the intent. Severity: polish.
- OBSERVED: MICAF comes on letter by letter: M at f253, I at f256, C at f259, A at f262, F at f265. The S of STUDIOS starts at f256 while MICAF is still arriving, and STUDIOS is complete by about f275.
- MICAF is small and red on black, which is low contrast. Check this against the approved logo at full resolution; do not change the proportions.

**14. f286–293: the glints.** Severity: weakens (the second glint is missing), polish (the spill).
- OBSERVED:
  - A bright flare sits at the top-left of the V (f287–289), moves to the top/right of the V (f290–292), and is gone by f293.
  - On f288–291 its bloom spills above the block's top edge onto the black.
  - I see no glint on the lower cut from f293 to f310.
- Test: track the peak brightness inside the lower slash on every frame from f286 to f320.

**15. f294–330: a fully static hold of 37 frames.** Whether this reads as a resolved hold or a dead one must be checked at normal speed.

**16. f331–353: the exit.** Severity: weakens.
- OBSERVED:
  - f331–334: the right piece is removed by a diagonal wipe.
  - f335–337: the left piece goes, leaving red fragments.
  - f335–338: all the type dims at once. It does not go letter by letter.
  - f339–342: the lower slash goes out.
  - f342–345: the V narrows to a hairline.
  - f346–347: the hairline brightens with a glow.
  - f348–352: it shrinks to a dim dot at the point where the spark started on the mark.
  - f353–360: black.
  - No spark flares at that end point. The brightest moment of the exit is the middle of the hairline at f346–347.
  - The exit takes about 7 frames for the faces and about 4 for the type. The build took about 30 frames for the faces and about 23 for the type.
  - The largest pan-speed spikes in the film (about f345 and f350) fall on the steps from wedge to hairline and from dash to dot.
- The end dot is on the same point of the mark as the f13 spark, but about 8% of the frame height higher on screen. The end lock-up is framed higher to leave room for the type. This is polish.
- Why it reads wrong: the type should "wipe away the way it came" and "a last spark flares there", and neither happens.
- Test: track each letter's alpha from f331 to f340, and the peak brightness and its position on every frame from f340 to f356.

**onion.png:** the burst and strand frames dominate it. It confirms the burst converges towards the lower right and that the lock-up sits in one consistent place. It adds no arc information about the mark.

---

## Against the stated intent
- **Shown:**
  - a dark frame, a spark, then a hairline
  - the faces sweeping from left to right
  - an accelerating push and the pass through the cut
  - a burst whose point ends at the lower right
  - parallel strands rolling to a slant
  - the strand widening into a glowing keystone
  - beams coming from the correct sides
  - the keystone going from light to colour, bottom to top
  - STUDIOS overlapping MICAF, letter by letter
  - the cut closing back to the point where it started
- **Weak or not shown:**
  - the widening and the lower cut are not two separate beats
  - the cut is not a dark window
  - I see no single red line, and no strands splitting group after group
  - the roll is not "quick then slowing"
  - the strands go out by a wipe, not farthest first
  - no single strand is ever left before the cut
  - the beams read as debris and the faces arrive frayed
  - there is no glint on the lower cut
  - the type does not leave the way it came
  - there is no final spark

## Must be checked at normal speed (the strips cannot show these)
- whether the thin lines strobe or alias during f137–192, where the pan speed is off the chart
- whether f25–28 reads as a tear or a pop
- whether f61–110 reads as a push or a freeze
- whether f139 and f248 flash
- whether f194–195 is felt as a cut
- the pace of the exit
- the f294–330 hold
- any sound

## Most important single problem
When the white clears (f103–108), the cut never becomes a dark window: from f105 to f132 the inside of the V reads as red face colour hatched with strands, unlike the clearly black notch at f241–247 at the same scale, so the "light in the cut" reveal does not register.

(Close second: f190–199. No single gold strand is ever left before the cut, so "that strand widens" has nothing to carry across it.)
