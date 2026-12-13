<!-- Saved by the main session, word for word, from the critic's hand-back: the critic's session could only read files.
     The critic opened only CRITIC_BRIEF.md, strips/strip_01-04.png, onion.png, motion.png and contact.png. -->

**Three most important issues (the critic's summary):**
1. f139–149: the burst almost stops (f139–144 look nearly the same), then lurches at f145 (6.00 s) as the convergence point jumps up toward the centre. The intent says the motion must never pause, and the point rises before it falls.
2. f185–199: the wall goes out all over the frame, not from the edges inward. The last strand before the cut (f192) is at the right edge and does not read gold. After the cut the count goes 1 → 3 → 1, so there is no single gold strand as the cut lands, and at f199→f200 that strand becomes the whole keystone in one frame.
3. f105–139: every strand, the gold one included, appears at full length in one frame instead of leaving the mark. The red left side opens about 5 frames before the orange right. From f129 the faces show streaks while still solid, then fade like flat cards with hard edges, and the V window stays a black ragged patch over the strands (f134–136).

---

# Critic 1: MICAF ident 01, blocking v09 (320x180)

Files viewed: CRITIC_BRIEF.md, strips/strip_01–04.png (f1–360, every row), onion.png, motion.png, contact.png. Nothing else was opened. Strip tiles are about 160 px wide, so anything that depends on 1–2 px of detail is marked uncertain.

## Timeline as seen (OBSERVED)
- **f1–12:** black.
- **f13:** spark, left of centre.
- **f14–25:** hairline grows on a diagonal. At f19 it has a pink/magenta halo for one frame.
- **f26–28:** the hairline opens into the V wedge.
- **f27:** a dot appears below the V.
- **f28–32:** the lower slash strikes, with a warm flare at f31–32.
- **f33–45:** white V and slash; the glow fades.
- **f46–60:** red face sweeps in from the left. It begins as a separate vertical bar (f46–50) with a gap to the V.
- **f61–72:** orange fills to the right.
- **f73–102:** full mark with little change in size (tile width about 45 → 49 px).
- **f97–102:** the V brightens, with a halo at its top.
- **f103:** the V's white clears from the centre.
- **f104:** dark window with white edges.
- **f105:** one gold strand runs from the mark's lower edge, left of the lower cut, down-left to the bottom of the frame. It is alone f105–109.
- **f110:** a second warm strand appears beside it.
- **f111–116:** red strands fan out to the left of and under the gold.
- **f116–117:** first orange strands on the right.
- **f117–121:** orange spreads out to the right horizontal.
- **f121–128:** a complete half-fan (left horizontal, then below, then right horizontal), with nothing above the mark. The mark grows as the camera pushes.
- **f129–132:** streaks appear on both faces.
- **f133–139:** the faces fade. At f134–136 there is a black ragged patch at top centre. By f139–140 the faces and white edges are gone.
- **f139–144:** a fan converges on a point at bottom centre. The top 10–15% of the frame is dark with a red glow. f141–144 are almost identical.
- **f145–149:** the point jumps up to the centre or above.
- **f150–156:** the point stays near centre and drifts right.
- **f157–163:** the point drifts down-right and leaves the frame at f164. A bright yellow strand runs from the point to the left edge f157–164.
- **f164–168:** strands turn parallel and roll through horizontal.
- **f169–180:** they keep rolling, slowing, to about a 35° slant. Red is upper-left, orange lower-right.
- **f181–186:** the wall.
- **f185–192:** strands dim and drop out. f191 has 3–4 left; f192 has one, near the right edge, more orange than gold.
- **f193:** new framing: steeper, thicker, centre-left, with three strands.
- **f194–195:** two strands.
- **f196–199:** one gold strand.
- **f200:** full-width pale-gold keystone, which keeps extending f200–204.
- **f205 onward:** camera pulls back.
- **f211–228:** red beams from lower-left, and orange beams from upper-right starting f214.
- **f229–240:** the left and right pieces have ragged edges.
- **f241–247:** keystone takes its colour bottom to top; the V is dark.
- **f248–250:** white edge at f248, grey at f249, white at f250.
- **f253–276:** MICAF lights letter by letter; STUDIOS starts about f258.
- **f287–291:** glint at the top-left of the V.
- **f292–330:** static hold.
- **f331–339:** faces wipe from top-right while the letters go out.
- **f340–341:** lower cut goes out.
- **f341–345:** the V closes to a hairline.
- **f345–348:** the hairline shortens to a point without growing.
- **f349–352:** spark flares and fades, at about the same screen point as f13.
- **f353–360:** black.

## Issues

### 1. The burst stalls, then lurches (f139–149). Severity: blocks, if confirmed at normal speed
- **OBSERVED:** f139–144 are near-identical tiles: the same fan, the same point at bottom centre, the same dark band at the top. At f145 (6.00 s) the point jumps upward, and it keeps rising f146–149. In motion.png, frame-to-frame change falls to about the level it had before the burst around f140–143. It then steps to its maximum (about 0.2) within roughly one frame at about f145, and the pan-speed trace leaves its baseline at the same frame.
- **INFERRED:** One of two causes:
  - a camera segment ends with an ease-out near 5.8 s and the next segment starts at full speed at 6.00 s; or
  - the dolly runs straight along the rays. Lines converging on the direction of travel barely change on screen, so the push stops reading once the faces are gone. The pulses that should carry the motion cannot be seen at this size.
- **Why it reads wrong:** the intent says "passes into them without the motion ever pausing". Here it stalls and then jolts at the centre of the move.
- **Test:** plot camera translation and rotation speed per frame for f130–160 from the curves, and pixel difference at 320 px for f138–147. If the camera speed holds but the pixel change dips, the cause is the radial geometry, not the curve.

### 2. The convergence point rises before it falls (f139–164). Severity: weakens
- **OBSERVED:**
  - f139–144: at bottom centre.
  - f147–152: at or above centre.
  - f153–163: moves down and right.
  - f164: leaves on the right.
- **Why it reads wrong:** the intent says it "drifts down through the centre and then sweeps out". Here the path goes up and then down, which will read as a bounce. This is consistent with the PLAN-VP-MONO failure in the brief.
- **INFERRED:** the point starts low because the fan only exists below the mark, and the camera's turn starts at f145.
- **Test:** find the point on each frame f139–164 (where the lines meet, at 320 px) and plot its height. It should be one curve moving downward.

### 3. Strands appear at full length instead of leaving the mark (f105, f110–121). Severity: weakens
- **OBSERVED:** f104 has no strand. At f105 the gold strand already reaches from the mark to the bottom of the frame, and it is the same length f105–108. Every strand in f110–121 also appears at full length; no part-length strand or moving tip is visible. The gold strand is evenly thin and does not get wider toward the frame edge, which would have suggested it is coming toward the camera.
- **Why it reads wrong:** the intent says it "leaves the mark and runs toward the camera". Appearing all at once reads as lights switching on.
- **INFERRED:** the strands are shown by visibility at a fixed length, or they grow in less than a frame.
- **Test:** measure the lit length of the gold strand on f104–107 at 320 px, or render f104–106 at 4 subframes.

### 4. The two sides do not open together (f110–121). Severity: weakens
- **OBSERVED:** f111–115 fan out red to the left while there is nothing to the right of the gold. Orange starts at f116–117 and reaches the right horizontal at about f120–121. Whether the two sides finish on the same frame cannot be told at tile size.
- **Why it reads wrong:** the intent asks for "sweeping out to both sides ... both sides finishing together".
- **INFERRED:** the gold strand is off-centre (lower-left), so the arc on the left is shorter. Either both sides use the same speed and the left finishes first, or the right side is given a delay.
- **Test:** for each frame f105–124, record the furthest lit angle on each side and compare the frames where each side reaches horizontal.

### 5. Faces streak, fade like flat cards, and the window stays black (f129–139). Severity: weakens
- **OBSERVED:**
  - f121–128: the faces are clean.
  - f129–132: streaks running in the strands' direction cross both faces while the face colour stays fully saturated. In contact f132 they reach almost to the cut.
  - f133–138: the faces lose opacity evenly, and their sharp outer edges stay visible until f137–138.
  - f134–136: the V window is a black ragged patch that hides the strands behind it. It is gone by f137.
  - The white edges are thick (about 3 px at 320 in contact f132) and may poke 1–2 px above the mark's top edge f113–132 (uncertain at tile size).
  - The white edges fade with the faces and are gone by f139–140, which matches the intent.
  - The fade from f129 to f139 takes about 0.42 s, close to the half second asked for.
- **Why it reads wrong:** the intent says no strand crosses the faces while they are solid, the faces "turn see-through gradually", and the mark "dissolves into its own strands". Streaks on solid faces read as scratches. A hard-edged even fade reads as a card dissolving, not as strands. The black patch reads as a hole in the burst.
- **INFERRED:** the strands are drawn in front of the faces, or show through them, from f129, before the face fade begins. The window is a separate dark element that fades later than the faces. This is consistent with the PLAN-WINDOW-TEXTURE and PLAN-FACE-OUT failures in the brief.
- **Test:** on f128–138 at 320 px, sample:
  - face colour away from the strands;
  - strand pixels inside the mark's outline;
  - mean brightness inside the V window against just outside it.

  If the window is darker than the strands around it on any frame after f133, the black patch is confirmed.

### 6. Strand weight and colour (f117–163). Severity: polish to weakens
- **OBSERVED:**
  - Near the mark (contact f132) and near the convergence point (f139–156), the strands merge into solid red and orange wedges. Separate rays only read toward the frame edges.
  - Strand widths vary visibly (f125–128, f169–186).
  - The left side is deep red f111–128 but coral/salmon pink f139–156. A vermilion band below the mark cannot be told apart from the red at tile size.
- **Why it reads wrong:** the intent asks for "one long, even, thin ray" and "deep red to the left".
- **INFERRED:** many strands overlapping near their origin add up toward pink and white, and perspective widens the strands nearest the camera.
- **Test:** count separate strands crossing vertical lines at 25% and 75% of the width on f128 and f150, and compare the RGB of left-side strands on f124 and f148.

### 7. The wall goes out everywhere, the last strand is not the gold one, and the count rises across the cut (f185–199). Severity: blocks
- **OBSERVED:**
  - f185–189: strands drop out all across the wall; the survivors are spread over the upper-left, centre and lower-right.
  - f190–191: a few strands remain on the right.
  - f192: one strand near the right edge, orange at tile size.
  - f193 (the new framing, which I take to be the cut): three strands.
  - f194–195: two strands.
  - f196: one gold strand.
  - No gold strand can be picked out in the wall f166–192, though it is clear f157–165.
- **Why it reads wrong:** the intent says the strands go out "from the outer edges of the wall inward toward the gold one ... until a single thin gold strand is left ... as the cut lands". Here:
  - nothing goes out edges-first;
  - the survivor before the cut is at the right edge;
  - strands are still going out after the cut;
  - the count rises from 1 to 3 across the cut, a break in continuity that weakens the match cut. This is consistent with the PLAN-BAR-ONEBYONE and PLAN-GATHER-SPREAD failures.
- **INFERRED:** the order in which strands go out is not keyed to their distance from the gold strand, and the second shot runs its own extinction timing instead of continuing the first.
- **Test:** for each frame f180–199, log the number of lit strands and the screen x of the gold strand. The target is:
  - a count that only falls, edges first;
  - one strand at both f192 and f193;
  - the gold strand at the same screen position on both sides of the cut.

### 8. The strand becomes the keystone in one frame (f199–200). Severity: weakens
- **OBSERVED:** f199 is a thin line and f200 is the full-width keystone, which keeps extending to f204. In motion.png, brightness goes from about 0 to its local peak at about f200–203.
- **Why it reads wrong:** the intent says the strand "widens into the middle piece". A one-frame jump will read as a pop and a flash.
- **Test:** measure the keystone's width per frame for f197–205.

### Outside the focus window
- **f73–102 (weakens; check at normal speed):** after the faces fill, the mark grows only about 9% over 1.25 s, and motion.png is near flat there. It may read as a hold before the push. "Accelerating" allows a slow start.
- **f19 (polish):** one-frame pink halo on the hairline.
- **f46–50 (polish):** the red face starts as a separate bar with a gap to the V.
- **f193–205 (check at normal speed):** the pan-speed trace spikes and swings over a single strand on black. This may be jitter or noise in the measurement.
- **f229–240:** ragged beam edges on the left and right pieces until about f240.
- **f292–330:** about 1.6 s static hold, probably what the MEDIA-FREEZE failure refers to.
- **f331–339:** the faces wipe while the letters go out, about 12 letters in about 8 frames. Whether "one by one" reads needs normal speed.
- **camera_B CAM-EASE-ENDS-START:** the intent asks for the camera to be "already pulling back" at the cut, so a second camera that starts without an ease is what the intent asks for. The Director should decide whether that flag matters. I did not open that file.

## Against the stated intent
- **Shown on screen:**
  - dark frame, spark, hairline, widening, second cut;
  - faces filling left to right;
  - the white clearing from the centre and leaving edges (f103–104);
  - the gold strand from the lower edge, left of the cut, alone for a moment (f105–109);
  - colour by direction (red left, orange right) and a continuing push;
  - faces and white edges gone in about 0.4 s;
  - the roll to parallel strands and a slant, with colours sorted;
  - one gold strand becoming the keystone;
  - red beams from lower-left and orange beams from upper-right;
  - keystone colouring bottom to top, and the cut lighting edge first;
  - letters, glint, reversed outro, hairline to a point, spark into black.
- **Not shown, or contradicted:**
  - strands that "leave" the mark (they appear at full length);
  - both sides finishing together (the left leads);
  - no strand crossing the faces (streaks from f129);
  - the mark dissolving into its strands (flat card fade and a black window patch);
  - no pause (stall f139–144, lurch at f145);
  - a point that drifts down through the centre (it rises first);
  - strands going out from the edges toward the gold one;
  - a single gold strand at the cut (1 → 3 → 1 across it);
  - "widens" (it happens in one frame).

## Must be checked at normal speed
- whether pulses are visible along the strands;
- whether f139–144 reads as a stall;
- whether the gold strand reads as coming toward the camera;
- the speed of the roll;
- whether the f103 clearing and the f200 widening read as pops;
- jitter at f193–205;
- whether the letters read one by one, in and out;
- the glint along the lower cut, which cannot be seen in the strips;
- sound.

## Most important single problem
At f139–144 the burst holds almost still and at f145 (6.00 s) it lurches upward, so the camera's pass into the strands stalls and jolts at the very moment the intent says the motion must never pause.
