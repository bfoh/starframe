<!-- Critic 11 (zero-context-critic), v12 blocking, 3 Dec 2026. Saved verbatim; evidence, not approval. -->

MICAF ident 01, blocking v12: zero-context critic report

Files read: /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v12/review/CRITIC_BRIEF.md, strips/strip_01.png to strip_05.png, onion.png, motion.png and contact.png in the same folder. I opened nothing else.

**Limits.** Each strip thumbnail is about 160x90, half the 320x180 render. A strand is about 1 px wide, so these thumbnails cannot show a single strand doubling or jumping by a pixel, and they add moiré of their own. The only full-size frames in the 150–254 section are contact f199 and f238. The onion is unreadable for this shot: strands that fill the frame cover everything, and an opaque black rectangle sits over the mark area, probably from how the onion is composited. It shows no arcs. In motion.png I read frame positions from the x-axis, calibrated on the cut (pan spike at about f275) and the single-line luma dip (about f267), to about ±2 frames. The dashed bands in motion.png (about f157–181, f193–213, f220–247) have no legend, so I don't say what they mean.

---

## 1. f150–188: turn from the slant to vertical

**OBSERVED**
- f145–152: the wall is still filling its top-left and bottom-right corners. All four corners are covered by f153.
- f157–168: the slant steepens gradually. f169–180: the strands go from about 70° to nearly vertical. f181 is vertical.
- In every thumbnail the strands stay parallel and evenly spaced. I see no black wedges, uncovered corners, missing patches or a sudden change of angle between neighbouring frames.
- At mid-height the gold strand sits at about 51% x (f145), 52% (f157), 54% (f169) and 55% (f181–192). It reads as a turn in place about the gold strand, with at most about 4% drift, which may be the camera.
- motion.png, frame-to-frame change: about 0.03 up to f155, a steep rise to a flat plateau of about 0.08 at f156–157, flat to about f181, then down to about 0.01 by f186.

**INFERRED**
- The turn reads as one rigid wall at an even pace.
- The curve shape suggests the start and stop are short: a rise over about 1–2 frames and a stop over about 5. Caveat: with 1-px lines the pixel-change measure saturates once strands move more than their own width per frame. So the plateau does not prove even speed, and the step does not prove a jolt.

**Needs normal speed**
- Whether the start at about f157 and the stop at about f182–186 feel mechanical.
- Whether 1-px strands shimmer or crawl while they rotate. At 320x180 this is likely, and the strips cannot show it.

**Smallest test:** measure the gold strand's angle per frame on full-size f150–190 and plot the angle and its first difference.

## 2. f188–254: upright, fold, hold, unfold, turn back

### Upright beat

**OBSERVED**
- f181–193: vertical strands in every thumbnail.
- Pixel change is near zero only for about f184–190.
- f194–198: a slight lean begins.

**INFERRED**
- The upright beat lasts roughly 0.3–0.5 s. In the strips it registers as a beat. Whether it is long enough to read needs normal speed.

### Fold, f194–213

**OBSERVED**
- f199–204: the rays converge on a point below the bottom edge at about 55% x (contact f199 is clean: even spacing at the top, red left, orange right, gold vertical at about 54%).
- f203–205: the convergence point rises into the frame and settles at about 55% x, 83% y, on the vertical gold ray, with a small dark dot.
- f203–208: the bottom fifth of the frame changes structure every frame:
  - f203–204: a bright orange mass at bottom centre;
  - f205: the point appears;
  - f206: a bright horizontal line from the left edge to the point;
  - f207: the line is darker;
  - f208: it is bright again;
  - f209–216: a dark red horizontal band under it.
- motion.png:
  - frame-to-frame change stays at its maximum (about 0.144) from about f193 to f213, while the fan already looks set in the thumbnails from f205;
  - mean luma climbs from about 0.10 to about 0.19 over about f198–209.

### Hold, f205–228

**OBSERVED**
- The fan shape looks nearly unchanged in the thumbnails over f205–228, about 1 s.
- By pixel change, the only quiet stretch is about f214–220, about 7 frames or 0.3 s. Change is back at maximum from about f221.

### Horizontal seam, f206–228

**OBSERVED**
- A horizontal edge runs through the convergence point at its height, clearest from the left edge to the point.
- Below it is a band of a different tone: dark red on the left.
- Above it on the left, just over the horizon, the near-horizontal rays read tan/orange and brighter than the red rays higher up. So the lower-left of the fan does not read "red to the left". This is low confidence at thumbnail size.
- f227–228: the seam starts to tilt.

### Unfold and turn back, f229–244

**OBSERVED**
- The convergence point sits at about 50% x in f229–232. Over f233–236 it slides down-left to the bottom-left corner, about half the frame width in about 4 frames. It is off-frame by f237.
- The gold ray tilts back to the slant over f229–240. The strands are parallel again by about f241–244.
- Contact f238: where the rays crowd near the off-frame point, the bottom-left corner is a solid red patch, not visible rays (a red wedge in the corner).
- Mean luma falls back to about 0.10 by about f241.
- Timing: the fold takes about 12 frames (f194–205 by shape, still changing to about f213). The unfold takes about 16 frames (f229–244).

### Reading against the intent

**INFERRED**
- The fold does not fully read as the same wall bending. Mean brightness doubles, a horizon-like seam and band appear under the convergence point, and the lower frame fills with a bright orange mass. The result looks like a different, brighter picture with a "floor", not the same strands tilted.
- Likely cause, not verified: strands that were off-screen while upright swing into frame as near-horizontal rays, and/or the rays are full lines continuing below the convergence point rather than rays starting from it. Either would add coverage and could bring the wrong colour into the lower-left, against "each ray keeping the colour it had upright".
- The point arriving from below the frame (f199–205) and leaving across the bottom-left corner (f232–237) makes the fold and unfold read partly as the fan sliding, not bending in place. This conflicts with "nothing slides sideways".
- Motion near the point in f203–208 and f232–237 is probably too fast to follow. This must be confirmed at normal speed.
- High change through the visually still fan (f205–213, f221–228) suggests the rays are still moving by sub-pixel amounts (camera drift or a residual turn), or shimmer/flicker. The f206/f207/f208 seam going bright/dark/bright may be flicker. Normal-speed and 1:1 checks are needed.
- Hold length: by shape about 1 s, which would be sufficient. By stillness about 0.3 s, which is short. Which one the viewer feels must be checked at normal speed.

**Smallest tests**
- 1:1 crops of f203–210 and f214–222 around the convergence point, played as a loop.
- Per-frame mean colour of the left third of the frame, upright (f185) against fan (f217).
- Count of strands visible on screen at f185 against f217.

## 3. Colour, f150–254

**OBSERVED**
- Slanted (f157), upright (f181–192) and slanted again (f245–254): red on the left through orange on the right, with dark red (not black) gaps between strands. The red-to-orange spread looks similar before and after the fold.
- In the fan (f205–232):
  - brightness roughly doubles (luma 0.10 to 0.19);
  - the bottom centre/right becomes a bright orange mass;
  - the near-horizontal rays left of the point read tan/orange (low confidence);
  - the band under the seam reads dark red.

**INFERRED**
- Colour is sensible during the turn. It is not stable through the fold: the fan reads as a brightness pulse of about 2x, not the same colours bent into rays. Possible causes:
  - overlap near the point;
  - rays not tapering;
  - extra strands entering the frame.

## 4. f250–274: gather to one line

**OBSERVED**
- f253–256: full wall.
- Black appears first at the top-left (f258, growing f259–260). The bottom-right only shows black from about f260–261.
- f262–264: a diagonal band around the gold strand.
- f265: about 3 lines. f266: 2. f267: the gold strand alone.
- In f265–266 the last survivors beside the gold appear to be on its left. This is low confidence at thumbnail size.
- Clearing takes about 10 frames (f257–267): many strands at first, fewer later, as intended.
- Continuity of the gold line:
  - it is first legible about f107–108 inside the mark, not f104; f103–106 show a dark rounded void growing inside the V;
  - it runs edge to edge from about f114–115;
  - it is continuously the brightest strand through the build, turn, upright, fan (the vertical ray from the point), unfold and gather;
  - f267–276: the same slant, about 54° (contact f120: about 54.6°), about 4% further right than at f120, consistent with camera drift;
  - f274/f275: the line is identical in position and width. No visible jump at the cut.
- "Brightening as the cut lands" is not visible in the strips over f267–276.

**INFERRED**
- The left side clears first mostly because of geometry. The gold strand is right of centre: by my estimate the top-left corner is about 200 px from it (perpendicular) and the bottom-right corner about 165 px. Equal removal by strand index therefore empties the left first. On screen it will read as not "both sides alike".

**Smallest test:** at full size, count the strands left and right of the gold per frame, f256–267.

## 5. f275–290: line to middle piece (keystone)

**OBSERVED**
- f276: the line runs from the bottom edge to the top edge.
- The bottom end lifts: about 90% height at f277, about 80% at f278, about 75% at f279. That is about 3 frames.
- Widening runs about f279–285, about 7 frames or 0.3 s, against the stated "about half a second". The largest step in width is f280 to f281 to f282.
- f279–281: the shape is a wedge, thin at its lower end and wider at the top. The lower end looks like a tapered tail before the flat bottom edge forms (about f281–282).
- f277–288: the top end stays at the top edge of the frame. The keystone's top edge coincides with the frame edge in f281–288, so it may be cropped.
- f289: the top first sits inside the frame as the camera pulls back.
- motion.png: pan-speed spike of about 145 %W/s at about f275–276, decaying to about f286, with ripples to about f305.
- Red fragments enter at bottom-left from f286.

**INFERRED**
- No hard pop.
- The bottom end retreats fast. Uneven widening along the length leaves a tail for about 3 frames. Only the bottom end visibly retreats; the top end is hidden by the frame edge, so "its ends retreating" reads one-sided.
- The pan kick right at the cut may read as a lurch. Check at normal speed.

**Smallest test:** a 1:1 view of f276–286 with a measured line width and both end positions per frame.

## 6. Other issues

- **f325:** the V fills grey for one frame before going white at f326. This reads as a glitch. (Weakens.)
- **f97–102:** white bloom spills above the top edge of the mark during the push-in. (Polish at blocking.)
- **f103–106:** the cut's white clears as a round black blob inside the angular V, not following its edges. (Low confidence. Weakens.)
- **f286–300:** the red and orange "beams" read as scattered dashes or confetti, not beams. (Polish at blocking. Check at normal speed.)
- **f288–307:** a fast pull-back, the keystone going from about 85% to about 30% of frame height in about 0.7 s, then settling. Whether it settles or stops dead needs normal speed.
- **Bookend:** the closing spark (f425–428) is at about 44% x, 48% y. The opening spark (f13) is at about 44% x, 57% y, so it closes about 9% of frame height higher. It may match relative to the mark, which sits higher at the end. (Polish, low confidence.)
- **Needs normal speed:** the camera "slower and slower" drift, the faint pulses along the strands (not visible in the strips) and strand shimmer.

## 7. Top three problems, most important first

1. **The fan, f198–232, is a different picture, not the same wall bent.** A horizontal seam and band under the convergence point appear in f206–228, brightness roughly doubles (luma about 0.10 to 0.19), and the lower-left does not stay red. (Blocks the intent.)
2. **The convergence point moves too fast through the frame.** It rises from below the frame (f199–205) and slides about half the frame width to the bottom-left corner in about 4 frames (f232–236), leaving a solid red wedge (contact f238). The fold and unfold read partly as sliding, and the region around the point is probably too fast to follow. The true still hold is only about f214–220. (Blocks or weakens; confirm at normal speed.)
3. **The line-to-keystone join, f276–285, is rushed and lopsided.** The bottom end retreats in about 3 frames, widening takes about 0.3 s not 0.5 s, a tapered lower tail shows f279–281, the top end is pinned to the frame edge and the keystone may be cropped f281–288, and the pan kick lands at the cut. (Weakens.)

Next in line: the gather clears the left side first (f258 against about f260) and may leave left-side survivors in f265–266.

**Most important single problem:** at f198–232 the fold makes the frame brighter and adds a horizon seam under the convergence point, so the fan does not read as the same wall bending into rays.

None of this is approval; the Director decides.
