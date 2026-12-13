# Critic 2 (zero-context-critic), MICAF blocking v07

Notes from an independent critic that read only `CRITIC_BRIEF.md` and the files it names, working from the last strip
back to the first. These are evidence, not approval. Each strip cell is about 160×90 px; positions are estimates in
strip-cell pixels.

## 1. Observed beat map
- **f1–12:** black. **f13:** a faint one-pixel spark at about (70, 51) of the cell.
- **f14–25:** a hairline grows up and to the right from the spark; its lower-left end stays fixed. **f19:** for one
  frame the line has a pink/magenta tint, while f18 and f20 are white.
- **f26–27:** the hairline becomes the full white V within 2 frames (f26 half-open wedge, f27 complete V). **f27:** a
  dot appears where the lower cut will be; **f28–29:** the lower slash is complete.
- **f29–45:** V and slash sit in a large soft halo that dims over these frames.
- **f46–73:** the faces fill from left to right. A thin red bar appears at the block's left edge (f46), grows to the V
  (f56–60), then the orange right part grows out to about f73 and slows as it arrives.
- **f73–102:** the full block, almost unchanged. Block width goes from about 44 to about 51 px by f108. Frame-to-frame
  change in motion.png is close to 0 here.
- **f97–102:** the white V brightens with bloom above the block. **f103–105:** the V clears from the centre (dark spot
  at f103), leaving a dark window with a thin lit edge.
- **f109–114:** a gold strand leaves the bottom of the cut and runs down-left to the frame edge.
- **f113–132:** red strands fan up-left from the left face and orange strands fan up-right from the right face, like
  wings. The lower half stays sparse. The push accelerates and the block grows to fill the frame.
- **f133–140:** the frame is full of strands, and the faces still show through as solid patches (orange square
  f133–137). They fade over f136–140.
- **f141–144:** a dark V area at top centre; the lit edges of the V cross the frame as a white X (f143–144).
- **f142–147:** the burst converges on a point at the bottom edge. f145, f146 and f147 are almost identical.
- **f148–149:** the convergence point jumps up to upper-centre, roughly y 85 to y 35–40.
- **f149–161:** the point drifts down (about 3 px/frame) and leaves the bottom of the frame around f161–162.
- **f162–168:** the vanishing point swings off to the right (f163–164). The lines are slanted down-right at f165 and
  roughly horizontal and parallel by f166–168.
- **f169–185:** the lines roll anticlockwise: about +5° at f169, about 25° at f175, about 30° at f180, then about 40° at
  f181 (they also look thicker), about 45–50° by f185. Red sits upper-left and orange lower-right.
- **f185→186:** most of the wall goes dark in a single frame. f187–194 thin out to about 6, then 2 strands; from
  **f195** one gold strand runs edge to edge and drifts right about 1–2 px/frame up to f199.
- **f199→200:** a match cut. The keystone takes the strand's screen position and widens over f200–204, with the
  strand's tail still visible below it until about f205. The pull-back shows from about f205–207, with the keystone
  shrinking from about 79 to about 45 px wide by f240.
- **f210–228:** red beams rise from the lower left and orange beams come down from the upper right; the pieces form by
  f225.
- **f225–240:** the left and right pieces have ragged, streaked outer edges. They look clean at f241.
- **f242–246:** the keystone turns from light to colour, bottom to top. **f247:** a coloured "M" with a dark V notch.
  **f248–250:** the cut lights white: edge at f248, grey fill at f249, full white at f250.
- **f253–265:** MICAF arrives letter by letter. **f256–276:** STUDIOS arrives, overlapping MICAF.
- **f286–290:** a bright point at the top edge of the V (the glint start). The rest of the glint path, including the
  lower-cut glint, is not resolvable.
- **f313–330:** no visible change.
- **f331–337:** the right piece breaks into black diagonal bands from the upper right; the left piece goes dark. An
  orange chip next to the top of the V and a dark-red remnant at the lower left are still there at f337. STUDIOS and
  MICAF dim as whole words over f333–338.
- **f339–340:** the lower slash goes out. **f338–342:** the V alone.
- **f342–345:** the V narrows to a hairline. **f345–348:** the hairline shortens towards its lower-left end; it goes
  gold-tinted at f346.
- **f349–352:** a spark dot with a small halo, the same size in every frame. **f353–360:** black.

## 2. Issues (most serious first)

**A. f142–149: the pass-through stalls and the convergence point moves the wrong way. Severity: blocks.**
- OBSERVED: After the camera enters the window, the burst's convergence point sits at the bottom edge for f142–147,
  and f145–147 are nearly identical. The point then jumps up about a third of the frame height in f147–149, and only
  then drifts down (f149–161). motion.png agrees: frame-to-frame change dips around f146 between a small rise at about
  f144 and the peak at about f153.
- Why it reads wrong: the intent asks for a move "without the motion ever pausing" and a point that "drifts down
  through the centre". Here it parks, jumps up, then comes down. The move reverses at the centre of the film.
- INFERRED: a discontinuity when the camera crosses the plane of the mark. Possibly a hand-off of the aim target or
  constraint near f147, or strands whose shared focus is tied to a point that swings when the camera passes it. Not
  verified.
- Smallest test: for every frame f138–165, find the convergence point (least-squares intersection of the detected
  strand lines) and plot its y. It should fall steadily, with no plateau and no upward step. Then view f140–152 at
  normal speed.

**B. f25–29: the tear and the "second cut a moment later" arrive as one event. Severity: weakens.**
- OBSERVED: The hairline is alone for 12 frames (f14–25). The full V opens in 2 frames (f26–27). The lower cut starts
  on f27 and is complete by f29, so it lags the V by about 1 frame.
- Why it reads wrong: the intent puts a beat between the widening and the second strike. At 24 fps these will probably
  read as one pop. This needs a normal-speed check.
- Smallest test: measure white-pixel area per frame f20–35 inside the upper-cut region and inside the lower-cut
  region, find the frame where each reaches half its full area, and take the difference in frames as the lead.

**C. The opening mark and the lock-up mark are coloured differently. Severity: weakens (brand continuity).**
- OBSERVED: In f61–108 (contact f66, f99) the left face is a deeper crimson and the right face a dull, brownish orange.
  In f250–330 (contact f262, f295, f327) the same faces are bright scarlet going to a saturated orange. It reads as two
  different colourings of one mark.
- INFERRED: the faces are shaded or exposed differently in the two shots, for example lit in one and emissive in the
  other. Not verified.
- Smallest test: take the mean HSV of the same left-face patch and right-face patch at f96 and at f300, and compare S
  and V.

**D. f73–108: the push reads as a hold, then a rush. Severity: weakens.**
- OBSERVED: The block is complete at f73 and grows only about 15% by f108; frame-to-frame change is close to zero
  through about f100. Most of the scale change happens f121–144, where the block goes from about a third of the frame
  to past full frame in about 1 s.
- Why it reads wrong: "accelerating" is satisfied in principle, but the first 1.3 s may look stopped. This must be
  judged at normal speed.
- Smallest test: plot the block's bounding-box width (log scale) for f70–145. A smooth ease-in curve is what the
  intent describes; flat-then-steep is what I suspect.

**E. f161–186: a very fast turn, then a possible step in the roll. Severity: weakens; needs a normal-speed check.**
- OBSERVED: The burst becomes parallel lines in about 6 frames (f162–168). The roll then turns roughly 3–4°/frame
  (f168–175) and slows (f175–180), but between f180 and f181 the angle seems to jump about 10° and the lines get
  thicker. The row break in the strip falls at that point, so I am not certain.
- motion.png shows the highest frame-to-frame change of the film (0.15–0.21) across about f143–185. That is thin,
  saturated, closely spaced lines moving fast, which could strobe or alias at 24 fps.
- Smallest test: measure the dominant line angle per frame (structure tensor or Hough) for f160–200 and plot angular
  velocity. It should be one decaying curve with no jump at f180/181. Then watch f155–195 at normal speed.

**F. f185–195: the strands go out mostly together, not one by one. Severity: weakens.**
- OBSERVED: Most of the wall goes dark between f185 and f186. Only the tail (f189–195) loses strands one or two at a
  time. The strands still lit at f186–190 are thin and dim; the wide, bright ones went first.
- INFERRED: if on-screen width stands for depth, the nearest strands went out first, which is the opposite of
  "farthest first". Not verified.
- Smallest test: count lit strands per frame f180–196 along a line perpendicular to them, and record each strand's
  on-screen width on its last lit frame.

**G. f331–353: the exit is compressed, and the type fades instead of wiping. Severity: weakens / polish.**
- OBSERVED: The faces leave in about 6 frames (f331–337), with fragments hanging on until f337. The build took about
  18 frames of beams plus a settle (f210–241). STUDIOS and MICAF dim as whole words (f333–338) instead of going letter
  by letter. The V closes in 3 frames (f342–345). The whole outro takes about 0.9 s.
- Why it reads wrong: "the way they came" is unclear in direction at this scale and is not matched in tempo.
- Smallest test: measure the brightness of each letter of STUDIOS f330–340 (does any letter go before the others?) and
  the lit face area per frame f328–340.

**H. f349–353: the last spark neither flares nor fades. Severity: polish.**
- OBSERVED: The spark is the same size f350–352, then goes from full to black in one frame (f352→f353). It lands at
  the same x as the opening spark but about 7–8 px higher in the 90 px cell.
- INFERRED: the lock-up mark sits higher than the opening mark (block at y about 24–54 versus about 31–61), so the
  spark matches its place on the mark but not its place on screen. Whether that bookend should match on screen is the
  Director's call.
- Smallest test: find the centroid of the brightest pixels at f13 and f349, and compare the mark's bounding box at f96
  and f300.

**I. Glint spill cannot be checked at strip scale (f286–312). Severity: needs checking.**
- OBSERVED: A bright point sits right on the block's top edge at f287–288, exactly where spill outside the mark would
  show. The measured QC reports PLAN-GLINT-SPILL.
- Smallest test: a full-resolution crop of f286–312 with the mark's outline overlaid, counting glint pixels that fall
  outside it.

**J. Smaller observations. Severity: polish.**
- f19: the one-frame pink tint on the hairline.
- f103–105: the window clears from the centre in only 2–3 frames, which may read as a blink.
- f104–120: the window is dark only for this stretch; from about f121 strands and faces show through it. The measured
  QC reports PLAN-WINDOW-TEXTURE.
- f225–240: the ragged outer edges of the pieces look clean at f241. Check that this clean-up does not happen in a
  single frame.
- f115–132: the strands fan mostly upward ("wings") rather than outward on every side like rays. Separate "group after
  group" waves cannot be told apart at this scale.

**K. Media flags.**
- OBSERVED: black at f1–12 and f353–360; near-static stretches at f73–100 and f313–330. I cannot tell from the strips
  which of these the measured MEDIA-BLACK and MEDIA-FREEZE refer to.
- The pan-speed spikes near f195–206, about f252 and about f354 fall where the content changes (the matched cut, the
  cut lighting white, the spark going out), not on camera moves. INFERRED: the estimator is reacting to those changes.
  The f199→200 cut still needs judging at speed.

## 3. Against the stated intent
**Shown in the frames:**
- dark frame and spark
- hairline growing from the spark
- left-to-right face fill
- centre-out window clear
- a gold strand leaving the bottom of the cut
- strands coloured by the face they leave (red left, orange right)
- faces fading as the camera arrives
- a point drifting down and out (f149–162)
- strands turning parallel, rolling to a slant and pushing closer
- a single gold strand drifting at the cut
- the match cut into the keystone, keystone with glowing edge and pull-back
- red beams from the lower left and orange beams from the upper right
- keystone turning to colour bottom to top
- cut lighting white edge first
- overlapping letter-by-letter type
- exit order: faces, lower cut, V to hairline, hairline shrinking to its start without growing, spark, black

**Not shown, or contradicted:**
- "without the motion ever pausing" and "drifts down": the f142–149 stall and upward jump.
- "a moment later": about 1 frame.
- "farthest first, the last few one at a time": mostly simultaneous at f186.
- "wipe away the way they came": type fades and the tempo is not mirrored.
- "flares and goes out": no flare peak and a hard cut-off.
- The same mark appears in two colourings.

**Not judgeable from the strips (must be checked at normal speed):**
- faint pulses along the strands
- whether the strands leave in distinct groups
- whether the deep red / vermilion / orange sort reads as a gradient
- glint path and spill
- strobing in f143–185
- whether f26–27 and f103–105 read as a tear or a pop
- the f199→200 cut
- the intended feel (precision, a promise of light)
- sound

## 4. Most important single problem
At f142–149 the move the whole film depends on stalls: the burst's convergence point sits at the bottom edge for about
5 frames, then jumps up a third of the frame before drifting down, which breaks "without the motion ever pausing" at
the centre of the ident.
