# Critic 13 (zero-context, blocking v13), verbatim

Read only `review/CRITIC_BRIEF.md` and its images. Notes are evidence, not approval.

MICAF ident 01, blocking v13 (320x180): zero-context critic report

I read only CRITIC_BRIEF.md, strips/strip_01 to strip_05.png (f1–468, every frame), onion.png, motion.png and contact.png.

What the evidence can and cannot show: each strip cell is about 160x90, half the render size. At that size single-pixel strands and individual light packets cannot be resolved. Only three wall frames appear at full size, on the contact sheet: f171, f213 and f256. onion.png is a dense crosshatch of every strand angle with a black block over the mark, so it says nothing about arcs or spacing. Packet travel, flicker, how the burst feels and overall pace must be judged in review.mp4 at normal speed. I flag those points below. Coordinates are fractions of frame height (0 = top), estimated from the cells.

---

1. Light in the strands, f140–306

OBSERVED
- f145–156: the wall is at its slant. Strands are fairly evenly and brightly lit (pink-orange), and the gold strand is clearly the brightest line.
- f157–192: as the wall turns upright the strands go a darker red and the whole frame gets darker. On motion.png, mean luma falls from about 0.10 at f158 to about 0.08 by f200.
- f181–196 and f241–256 (upright): the only structure I can see inside the wall in the cells is a faint diagonal or chevron banding. These are lighter and darker patches that run across many strands at once and shift between cells. I cannot follow any single packet with a head and tail from one cell to the next.
- Contact f171 (mid-turn, full size): strands are lit along most of their length, with some brighter stretches. Nothing reads as a bright head with a fading tail.
- Contact f256 (upright, full size): the strands, the red ones on the left most of all, look broken into dashes. Bright segments are separated by dark breaks, and the breaks are staggered from strand to strand. It reads as a field of dashed lines, not as continuous strands carrying moving light.
- f205–233 (fan): the only strong light activity is round the point. There is an irregular orange cloud right of the gold strand and a muddy dark-red mass left of it, and their outlines change from cell to cell (compare f217, f219, f221, f224). Further out the rays are even, and I see no separate packets shooting outward along them.
- motion.png, global pan speed: rises from about 50 to 94 %W/s over f178–192, drops to about 0 in the fan hold (about f220–223), runs about 57 falling to 45 %W/s over f242–267, and is 0 after about f279. The QC warns VID-PAN-SPEED and VID-PAN-KICK.
- Is the gold strand always the clearest line? Mostly yes, with these exceptions:
  - f205–209: it loses contrast where it passes through the orange cloud at the point.
  - f210–212: the burst swamps it, and it is hard to find at all in f211–212.
  - f289–292: several neighbouring strands near the middle look almost as pale and bright as the gold one.

INFERRED
- The pan reading is not the wall sliding, because the gold strand never travels across the frame in the cells. The measured pan follows the packet speeds the intent asks for: it rises as the wall reaches upright, is zero in the fan (where packets go out in every direction and cancel), and falls as the wall calms.
- If so, the packets move as one coherent field, at about the same speed and with timing linked from strand to strand. That fits the diagonal banding. At normal speed this risks reading as a texture scrolling up the wall (escalator or barber-pole), not as packets "at their own moments".
- The dashes at f256 suggest the strand between packets is dimmed almost to off, so the strand itself breaks up instead of looking lit.

AGAINST THE INTENT
- Met in the frames: the gold strand is lit throughout, and the wall darkens as it turns upright and folds.
- Not shown in the frames: packets with a bright head and fading tail, travelling at their own moments, and packets shooting outward in the fan. The frames show either nothing I can resolve, a coherent banding, or dashes.
- Whether the packets get faster and calmer at the right moments can only be seen at speed.

Severity: weakens, and possibly blocks, because this is the act the ident is built around.

Smallest tests:
- Crop one strand from f180–192 at full size and check each packet has a head and a tail and that neighbouring strands are out of step.
- Re-run the pixel motion QC with packets switched off. If the pan warning disappears, the packets are moving as one block.

---

2. The turns, f150–188 (in) and f248–286 (back)

OBSERVED
- Turn in:
  - The wall completes about f149–152; its corners are still black in f145–148.
  - It turns from about f153 to f186. The gold strand's tilt shrinks steadily through f157–180 and it is vertical by about f181–186.
  - Frame change sits at about 0.075 from f157 to f180, then falls to about 0.01 by f187, so it eases into upright.
- Turn back:
  - The wall is upright through f256, tilts from f257, and is back at its original slant by about f282–284.
  - Frame change sits at about 0.065 from f258 to f278, then drops steeply over f279–287.
- In both turns:
  - The turn back passes through the same poses as the turn in, in reverse.
  - Colours stay put across the frame, red at the left and orange at the right.
  - The gold strand pivots in place, with no sideways slide visible.
- Durations are close: about 33 frames in, about 28 back. However, the turn in starts while the wall is still finishing (frame change ramps up from about f143). The turn back runs straight into the gather: the first black wedge appears top-left at f288, with no beat at the slant.
- No strand visibly jumps, doubles or disappears at cell size. The cells for f157–168 and f265–280 show moiré, which may only be cell aliasing.

INFERRED: the mirror is broadly right. Because there is no hold after the turn back, the turn back and the gather may run together into one move.

AGAINST THE INTENT: "turns back to its original slant the way it came" is met as far as the cells show. "Smoothly and at an even pace" needs a normal-speed check.

Severity: polish.

Smallest tests:
- Plot the gold strand's angle per frame for f145–192 and f250–290, and overlay the turn back time-reversed on the turn in.
- Check f160–175 at full size for strands crawling or aliasing.

---

3. Fold, burst, fan and unfold, f188–248

OBSERVED
- Fold:
  - f193–198: strands start to lean toward a point below the frame.
  - f199–204: the convergence is obvious. An orange glow builds at bottom centre (f201–204), but no point is visible yet.
  - f204 to f205: the dark point appears already well inside the frame, at about 0.88. It barely moves through f209.
- Burst:
  - f209 to f210: the point sits higher, at about 0.81. Around it appears a hard-edged, solid-looking disc, red on the left and orange on the right, with a radius of about half the frame height.
  - f211: the disc reaches the top of the frame.
  - f212: the whole frame is flooded.
  - f213: back to distinct rays, with a glow round the point.
  - Mean luma roughly doubles (about 0.085 to 0.168), peaks at about f211, is back to about 0.10 by f216 and about 0.08 by f228. The largest frame-to-frame change (0.109) is at about f209–210.
- Fan hold:
  - f213–228: the point stays at about 0.8, and the cloud around it changes shape every cell.
  - Frame change dips only briefly, in a V shape, at about f218. There is no plateau of stillness.
- Unfold:
  - f228 to f229: the point appears lower, at about 0.9, in one step.
  - It sits there through f229–233, is at the bottom edge at f234 and has gone by f235.
  - f235–240: rays straighten from a convergence below the frame. They are upright and parallel by f241.
  - The point goes straight down; its horizontal position stays at about 0.53.
- Timing: the fold looks like about 17 frames (f193–210). The unfold looks like about 12 frames (f229–241), though the frame-change curve shows unfold energy from about f223.
- Upright hold after the unfold: about f241–256, roughly 16 frames.

INFERRED
- The point may move in steps (f204/205, f209/210, f228/229) instead of along a continuous path. If so, it pops in and pops out. Over a hundred rays converge on it, so the rays near the point would swing abruptly in exactly those frames. These are the most likely frames to be too fast to follow.
- The burst at f210 has a clean round edge. It reads as a shape switching on (a pop or shockwave), not as light running out along the rays. It reaches the edges in about 2 frames and visually collapses in 1 frame (f212 to f213). At 24 fps that is likely to read as a flash.
- The cloud at the point in f205–233 reads as a smudge of overlapping rays that keeps changing shape. At speed it may read as flicker rather than light shooting outward.

AGAINST THE INTENT
- "Floods out of the point to the frame's edges within a few frames": the timing is literally met (f210–212). But the flood looks like a solid disc, and "settles back into the racing packets" happens in about one frame.
- "Unfolds the way it folded, its point going straight back down out of the frame": the direction is met. Whether the motion is continuous, and whether the unfold mirrors the fold in pace, the cells cannot confirm, and the step at f228/229 suggests it does not.

Severity: weakens. If the burst reads as a glitch at speed, it blocks.

Smallest tests:
- Track the dark point's vertical position per frame over f198–240. It should be a smooth eased curve, with the unfold mirroring the fold.
- View f206–216 at normal speed and at quarter speed.

---

4. The gather, f282–306

OBSERVED
- f282–287: the wall is at its slant. Mean luma rises to a local peak of about 0.11 around f287, so the wall brightens just before it goes out.
- f288: a black wedge appears in the top-left corner.
- f289–292: in the cells the strands look fewer, brighter and more widely spaced across the whole frame than in f288. Several near the middle are pale, almost white.
- f293–296: the remaining strands form a diagonal band round the gold strand.
- f297: about 5 lines.
- f298 (contact, full size): the gold strand plus one orange strand on each side, alike on both sides.
- f299: the gold strand alone.
- f299–306: the gold line runs alone from edge to edge and is slightly brighter and glowier by f304–306.
- The whole gather takes about 11 frames (f288–299, about 0.46 s).

INFERRED
- f288 to f289 looks like a step change in density and brightness, not strands going out from the outer edges inward. However, the frame-change curve shows no spike there, so this may be an artefact of the small cells.
- The whole wall brightens before it goes out (f283–292). The intent does not ask for that (only the last gold strand brightens), and it lets the neighbours compete with the gold strand.

AGAINST THE INTENT
- The end of the gather is met: the last pair (f298) is symmetrical, and the gold line is left alone from edge to edge.
- "Outer edges inward ... many at first, fewer each frame" is visible only in the tail (f293–299). The start (f288–289) cannot be confirmed as edges-inward from the cells.
- The gather is quick compared with the turns. At speed, check whether it reads as the wall closing in or as being switched off.

Severity: weakens.

Smallest test: count the lit strands left and right of the gold one in each frame over f284–300. Both sides should match, and the count should only go down.

---

5. The line becomes the middle piece, f307–325

OBSERVED
- f306 to f307 (the cut): the line keeps the same position and angle, so continuity across the cut holds. motion.png shows a pan spike of about 144 %W/s at about f307, and the brief's camera B QC fails CAM-EASE-ENDS-START.
- f307–312: the line shortens at both ends. By f312 it spans about 0.14 to 0.78.
- f312 to f313: in the cells the line is longer again, with its top end back at the top edge of the frame (about 0.02 to 0.79). It stays long and thin through f313–315.
- f315–321: it widens into a parallelogram. Its top end is at or near the top of the frame until about f320, and its lower end becomes cut flat. f317 shows a narrow taper at the lower end.
- Nothing is left hanging below the lower end.
- f318–319: the first red fragments appear at bottom left.

INFERRED
- If confirmed, the lengthening at f312 to f313 is a one-frame jump backwards, directly contradicting "ends retreating smoothly".
- One possible cause: the camera move (starting at full speed, per the CAM-EASE-ENDS-START fail) and the line's own draw-in are fighting each other.
- Apart from that, the widening over f315–321 looks smooth.

Severity: blocks if confirmed, because it is a visible pop just after the cut.

Smallest test: measure both ends of the line in each frame over f305–322.

---

6. Anything else

- f25 to f26: the hairline becomes a wide V-shaped wedge in one frame, and f27 adds the lower cut as a dot. The "widening from the hairline" takes 1–2 frames, which risks a pop at speed. Severity: weakens; check at normal speed.
- f319–340: the beams read as scattered red and orange shards, like confetti strewn along the diagonal from the corners. The left and right pieces have ragged, hair-like torn top edges through about f331–340 and only look clean by about f345. This reads as glitchy and cheap, not as beams of light building the pieces. The pan-speed trace is also jagged over f307–339. Severity: weakens.
- f397–399: the glint makes a soft white bloom above the top edge of the mark, which is spill outside the mark. This matches the brief's PLAN-GLINT-SPILL fail. Severity: polish.
- f356–358: the cut lights its white edge first (f356), then shows a grey fill for one frame (f357), then turns white (f358). This matches the brief's PLAN-CUT-GREY-A fail. Severity: polish.
- f439–447: the letters going out and the faces wiping away overlap within about 8 frames, and letter fragments (MIC / STU) are still there in f444–446 after most of the faces have gone. This exit takes about 1 s and follows a static hold of about 2.2 s (f385–438). The balance needs checking at speed.
- f1–12 and f461–468 are black, and f457–460 is the closing spark. Nothing wrong seen there.

---

7. Three most important problems, most important first

1. The strand act (f150–288) does not show light travelling as packets. The frames show a faint coherent diagonal banding (f181–196, f241–256), strands broken into dashes (contact f256), a changing smudge round the point in the fan (f205–233), and a long dim stretch while the wall is upright. The measured pan pattern suggests the packets move as one block.
2. The burst and the point (f204–235). The dark point appears to move in steps (f204/205, f209/210, f228/229). The flood is a hard-edged disc that reaches the frame edges in about 2 frames (f210–212) and collapses in about 1 (f212 to f213), with mean luma doubling. It risks reading as a pop or flash, not light flooding out.
3. Continuity at both ends of the change from wall to mark. The gather seems to start with a step (f288 to f289: a black corner, then suddenly fewer and brighter strands), and the line seems to lengthen again at f312 to f313 instead of drawing in smoothly. Both need checking at full size; each would be a visible break if confirmed.

Most important single problem: across the 5.5 s strand act (f150–288) the light does not show as packets with heads and tails travelling at their own moments, only as a coherent banding moving through the wall or as strands broken into dashes (f256), so the central act risks reading as a dim, flat striped texture; this must be checked in review.mp4 at normal speed.

Files read:
/Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v13/review/CRITIC_BRIEF.md
/Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v13/review/strips/strip_01.png to strip_05.png
/Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v13/review/motion.png
/Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v13/review/onion.png
/Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v13/review/contact.png
