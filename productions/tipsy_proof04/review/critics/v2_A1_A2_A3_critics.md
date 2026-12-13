# Proof 04 v2: zero-context critic reports (verbatim), 22 Nov 2026

Evidence only. These critics saw the word in the frames (NOT blind viewers); their notes never approve anything.
Local frame N = global frame N + 143. Packs: review/packs/{A1v2,A2v2,A3v2}/ (compare.mp4 = v1 | v2).

## Claude's verification of motion claims against the camera plans (camera/*/camera_plan.json)
- A2v2 "cut flagged at f129 ... letters switch on with a keyframe" (INFERRED by the critic): REFUTED. Camera steps over
  global f262-280 fall smoothly from 0.89 to 0.32 m/frame (largest frame-to-frame step change in the whole path 0.065 m);
  letters are static geometry. The pixel cut detector reacted to the word and the distant flank tops appearing over the
  lip at the same moment (luma jump 0.003, below any cut threshold for a real edit). VERIFIED from the plan.
- A2v2 "the camera's vertical direction reverses around the stall": REFUTED. Camera z rises monotonically over global
  f240-300; the wall's image motion comes from the pitch easing 17 -> 0 deg while rising. VERIFIED from the plan.
- A3v2 "f35-48 the camera nearly stops": the camera does NOT stop (24-29 m/s over global f150-200, MEASURED). The image
  barely changes because the camera moves toward distant geometry while yawing; perceptually it reads as a stall
  (OBSERVED by two critics, v1 and v2). Real perceptual problem, wrong mechanism.
- A3v2 kicks at local f111/126/130: the plan's largest step change (0.109 m/frame^2) is at global f267, the braking into the
  reveal key. Real deceleration, smooth in the plan; must be judged at normal speed.

## A1v2

**A1v2 critic report.** I used only the strips, contact, onion, motion and video_motion.md files. The strip tiles are small, so I can't confirm fine spacing at that size.

**Observed sequence**
- f1–24: a low-angle, very close view of one long grey beam lying diagonally across the frame. A dark ribbed block sits top-left against the navy sky. The shot is already moving at f2: motion.png jumps from 0 to its peak, and pan speed is about 35–40 %W/s up to about f22. There is no ease-in.
- f25–48: the right end of the beam comes into view. Ground enters at the bottom from about f31, with a small stair form in contact f31.
- f49–72: the beam shrinks to a block left of centre. The ribbed block shifts to its right and becomes a tower (f61 on). A cylinder sticks out of its left end (f61–84).
- f73–96: an upright slab appears at the left edge. A Y appears (about f79), then a P (f86–88).
- f97–120: the P and S overlap and read as "B" (f97–108). Then "TIP5Y" with T and I overlapping (f109–120).
- f121–132: TIPSY can be read, but T and I still overlap. It is clean by about f133.
- f143–168: held still (motion.png is flat at zero), about 1.1 s.

**1. Foreground, midground, background**
- OBSERVED: in f1–24 there are only two layers: the bright beam against the sky. The ribbed block is barely in frame.
- OBSERVED: in f31–96 the ground, ribbed tower and sky are all dark and similar in tone, so they merge. Only the grey letter-blocks stand out.
- OBSERVED: in f133–168 the foreground is a flat ledge band, the midground is the word, and the background is two dark stepped towers cropped at the frame edges plus empty sky. The layers separate by tone, but there is very little depth.

**2. Different compositions before a letter can be read**
- OBSERVED: three. f1–24 is the beam filling the frame. f25–60 is the beam seen as an object, with ground appearing. f61–78 is block, cylinder, upright and tower.
- OBSERVED: all three show the same object from a similar low angle. It plays as one continuous pull-back, not three different views.

**3. Scale and immensity**
- OBSERVED: the scale cues are the low camera angle (f1–48), the repeated fins on the ribbed block, and the stairs (around f31, small and brief).
- OBSERVED: there are no human-scale cues such as doors, windows or steps of a known size, and there is no repetition going back into the distance.
- INFERRED: the world does not feel immense. It reads as a few blocks on a plinth.

**4. Plain or empty sections**
- OBSERVED: f1–24 is essentially a plain grey wall against the sky.
- OBSERVED: f133–168 is mostly empty sky above a flat ledge.
- OBSERVED: nothing reads as a corridor.

**5. When the word can be read**
- OBSERVED: first single letter: Y at about f79 (it is partial in contact f77).
- OBSERVED: first two adjacent letters: "PY" at about f86–88.
- OBSERVED: whole word: f121–128, and cleanly from about f133.
- OBSERVED: the word arrives letter by letter. Y and P already have recognisable letter shapes when they first appear.

**6. Supports and props**
- OBSERVED: there are no columns under the letters in the final hold.
- OBSERVED: the cylinder (f61–84) looks like a pipe, and the ribbed block looks like a radiator or rack.
- OBSERVED: the left upright (f73–96) looks like a post.
- INFERRED: all three read as technical props, not as architecture.

**7. Final frame (f168)**
- OBSERVED: the word looks level, upright and evenly spaced. T–I may be slightly tight, but I can't confirm that at this size.
- OBSERVED: it is centred. The side margins are about 61 and 65 of 321 px, and it sits around mid-height.
- OBSERVED: it is seen straight-on at eye level, covering about 60% of the width, with almost no side faces showing, on a thin ledge.
- INFERRED: it reads as a flat title, not a monument.

**8. Movement continuity**
- OBSERVED, motion.png: pan speed drops sharply from about 40 to about 12 %W/s near f20–24. This is a clear change of speed. It needs checking at normal speed.
- OBSERVED: VID-PAN-KICK is flagged at f45 and f50. Pan speed swings between about 13 and 25 over f46–58.
- OBSERVED: in the strips, the ribbed block looks shifted between f60 and f61, but motion.png shows no spike there. Check f58–63 at full size.
- OBSERVED, landing: speed dips near f120, rises near f128, dips near f132, rises again near f137, and stops about f142. That is two re-accelerations instead of one ease-out.
- INFERRED: separate curve segments, or letters moving on their own timing during the final alignment.
- OBSERVED: a speed of about 40 %W/s over f3–22 is about 2.8× the 14.3 guideline. Strobing and judder can only be judged at normal speed.

**Issues**

| Frames | Severity | Problem | Smallest test |
|---|---|---|---|
| f79–133 | Blocks | Letters are readable as letters as soon as they appear, so the word never "resolves by perspective" in one moment. | Re-block so that no part reads as a letter before one chosen alignment frame. Check single frames at f79/f100/f120. |
| f1–78 | Blocks | One object and an empty sky. No immense world, and none of the hidden relationships emerge. | Contact sheet of 6 frames from f1–78: do they show more than one place? |
| f115–142 | Weakens | Stuttering landing. | Plot the camera's speed curve from the scene over f110–145. |
| f1–24 | Weakens | Starts already moving at high speed. | Watch at normal speed for strobing. |
| f143–168 | Weakens | A short, flat, frontal title end. | Compare a slightly lower, three-quarter view where the letters' side faces show. |

**Against the intent**
- "Monumental surfaces": partly met by the low angle in f1–48. INFERRED: the beam may be part of the T.
- "Immense world": not shown.
- "Hidden relationships emerge": only weakly. The P+S "B" overlap (f97–108) is the one real hidden relationship that perspective reveals.
- "Resolve into one word by perspective alone": the word assembles gradually, mostly by uncovering letters that were already letter-shaped.

**Most important single problem:** the letters can be read individually from f79 (Y) onward, so the payoff becomes a gradual reveal of letters instead of a single moment where perspective turns architecture into a word.

## A2v2

**Critic report: Proof 04 A2v2, Workbench clay blocking**
I read only the CRITIC_BRIEF.md, strips/strip_01.png, strips/strip_02.png, contact.png, onion.png, motion.png and video_motion.md, all in /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_proof04/review/packs/A2v2/. The strip thumbnails are about 160 px wide, so small jumps must be checked at full size.

**Observed (motion, frame by frame)**
- f1–48: a pale cornice slab in the upper left sinks and shrinks smoothly. From f25 a ribbed dark block appears behind it. In motion.png the pan speed is already about 45 %W/s at f2, so the shot starts moving at full speed with no ease-in.
- f49–72: the slab leaves frame left (gone by about f67). The frame becomes one dark diagonal plane plus navy sky. Pan is near 0.
- f73–80: a stepped edge sweeps from the right edge (f73) to a centred peak (f78). Pan spikes to 152 %W/s (VID-PAN-KICK at 74, 75, 78, 79), then drops to near 0 for f80–84. That is a kick followed by a stall.
- f84→f86: the peak seems to leave frame left within two frames. This needs a full-size check.
- f85–120: steady pan of about 40–45 %W/s, roughly three times the 14.3 guideline. The banded wall climbs from the bottom fifth to about two-thirds of the frame.
- f118–128: the pan slows to near 0 within about 5 frames, leaving an almost-stopped shot of wall and sky.
- f129: the motion script records a cut here (luma jump 0.003). Letter tops are visible in f129 and not in f128, and the tower at the right edge changes.
- f129–150: the largest frame-to-frame change in the film (0.028). The wall edge drops and the word drifts down in frame until about f157.
- f157–168: a dead hold of about 0.5 s.

**Inferred**
- INFERRED: the wall rises in frame during f97–128 and falls during f129–157. So the camera's vertical direction reverses around the stall, and the actual "rise behind the edge" lasts only about the last 1.2 s.
- INFERRED: the f74–80 spike may partly be the measurement locking onto the repeating steps, because frame change shows only a mild bump there. Whether it reads as a whip has to be checked at normal speed.
- INFERRED: the cut flagged at f129 may mean the letters switch on with a keyframe rather than being uncovered as the camera clears the wall. Smallest test: render f126–132 at 640 px with the wall hidden and see whether the letters already exist at f126.

**Against the stated intent**
- "Architectural world": partly met. There are architectural masses: cornice, ribbed facades, stepped peak, terraces.
- "Immense": not met. See Q3.
- "Rises behind a foreground edge": met only in f121–157.
- "Complete word in one short moment": met.

**Answers**
1. **Foreground, midground and background.** OBSERVED: clear separation in f1–48, with the pale slab in front, a dark ramp in the middle and the ribbed block plus sky behind. Weak in f49–128, where mostly two values remain: dark grey plane and navy sky. In f133–168 the wall is in front, the letters in the middle and the flanking towers behind. However, the letter bases meet the top of the wall, so the depth between occluder and word cannot be read.
2. **Compositions before the word reads.** OBSERVED: six ranges: f1–30 slab, f31–54 slab plus ribbed block, f55–72 single diagonal plane, f73–84 stepped peak, f85–108 low terrace plus block, f109–128 banded wall. INFERRED: about four are meaningfully different; the pairs f1–30/f31–54 and f85–108/f109–128 are variations of each other.
3. **Scale cues and immensity.** OBSERVED cues: vertical ribs (f25–108), steps on the ramp and the peak (f13–24, f73–84), courses on the wall (f109–168), towers flanking the word (f133–168). There is nothing of known size (no doors or windows), and the sky is flat. INFERRED: the world does not feel immense. The f1 slab looks close rather than big.
4. **Plain wall or empty space.** OBSERVED: f109–128 is a plain banded wall under empty sky. f61–72 and f85–100 are mostly a bare plane against about 50–60% empty sky.
5. **Legibility.** OBSERVED:
   - First single letter (the T crossbar): about f131.
   - Two adjacent letters ("TI"): about f132.
   - Whole word: legible by about f133 and fully clear of the wall by about f137.
   - All five letters rise together, in one moment of about 0.33 s.
   - The wall has courses, so it reads as a physical object. INFERRED: but its ruler-straight horizontal edge cuts every letter at the same height, so the reveal behaves like a wipe.
6. **Supports under the letters.** OBSERVED: no columns under the letters; they sit on the top of the wall. A thin pale post at the left edge (f133–168) reads like a stand or technical prop. INFERRED.
7. **Final held frame (contact f168).** OBSERVED: the word is level, upright and evenly spaced at this size. It sits vertically centred and about 1% left of horizontal centre. It is seen face-on with no visible thickness. INFERRED: it reads as a flat title resting on the wall, not as a monument.
8. **Continuity problems.**
   - Starts already moving at f2.
   - Kick at f74–80, then a stall at f80–84.
   - Possible jump at f84–86.
   - Fast pan f85–120.
   - Slows to almost nothing at f118–128 just before the reveal.
   - Flagged cut at f129.
   - The fastest motion of the film comes during the reveal (f129–150), then a short hold.
   - Perceived speed, the whip at f74–80 and the length of the hold all need normal-speed viewing.

**Severity**
- **Blocks:** f1–128 does not build scale.
- **Blocks if visible at speed:** f74–80, f118–129.
- **Weakens:** the hold length and the flat final frame.

**Most important single problem:** nothing in f1–128 shows scale or where the word lives, so the reveal at f129–137 plays as a straight-edge wipe over a plain wall rather than a camera rising past a physical edge into an immense space.

## A3v2

**A3v2 critic report.** Sources: strips f1–168, contact.png, onion.png, motion.png and video_motion.md in /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_proof04/review/packs/A3v2/. The strip thumbnails are about 160 px wide, so anything at letter level needs confirming at full resolution.

**Issues**
1. **f80–120: the stair reads as a grey wall.** OBSERVED: the stair face fills 70–85% of the frame. It shows only faint horizontal lines, and the sky is a thin band at the top. It is worst at f97–116. INFERRED: the camera is too close and too low, and treads and risers have the same tone, so the steps read as a slab. Severity: blocks. Test: one still at f100 with the camera pulled back or with tread/riser contrast. Does it read as stairs?
2. **f35–48: the camera nearly stops, then speeds up.** OBSERVED: the row f37–48 is almost identical frame to frame. Pan speed drops to about 0 near f40, then climbs to 27 %W/s around f62–70 (VID-PAN-SPEED WARN; guide 14.3). INFERRED: the keys are badly spaced or the yaw reverses. Severity: weakens. Test: plot camera location and rotation derivatives for f25–75.
3. **f108–132: three speed kicks.** OBSERVED: VID-PAN-KICK flags f111, f126 and f130, and the pan curve dips near zero twice. I cannot see a hitch in the strips. INFERRED: the estimator may be failing on the low-texture slab, or the hitch may be real. Must be checked at normal speed and against the camera f-curve.
4. **f12–105: the horizon tilts.** OBSERVED: the floor edge is level at f1, slants up to the right by f16, is steepest at f40–60 and is level again by about f105. INFERRED: this is either camera roll or yaw perspective, and I cannot tell which. Test: read the roll channel.
5. **f1 starts at full speed.** Pan is about 16 %W/s from f2, with no ease-in. Polish, unless a mid-move start is intended.
6. **The word keeps moving after it is complete.** OBSERVED: the onion shows the word at two heights and sizes. From f129 to about f148 it sinks and grows, braking over about 8 frames (f135–143), with a small blip around f145–148. It is static only from about f150, so the hold is about 0.75 s. Whether it "stops dead" or settles needs real-time viewing.

**Questions**
1. **Depth layers.** f1–20: the floor is foreground, the flanking fin walls are midground, and flat navy sky is the background. They separate by tone (OBSERVED). f25–75: the right wall has gone, leaving one fin wall over bare floor. f80–120: there is no midground, only slab and sky; depth collapses (OBSERVED). f133–168 has the clearest layers: a dark step band in front, the word on a pale plinth, stepped towers at the sides and sky behind. At no point is there anything distant beyond the sky (OBSERVED).
2. **Compositions before the word is readable (about f122).** There are three: (a) a symmetric corridor, f1–18; (b) a diagonal left wall over floor, f20–75, which morphs continuously out of (a); (c) the grey slab, f80–120, which is empty. So only about two are meaningfully different.
3. **Scale.** The cues are the repeating fins getting smaller into the distance (f1–60), the stair lines (f85–128) and the end towers. There is no object of known size (OBSERVED). INFERRED: it reads as a tabletop model, the fins look like planks, and it does not feel immense.
4. **Wall, corridor or empty space.** f80–120 is a plain wall. f1–20 is a generic open-roof corridor or canyon. f37–60 is empty sky over bare floor in the upper half of the frame.
5. **When the word reads.** These are OBSERVED at thumbnail size:
   - First letter (the T crossbar): about f117–118.
   - Two adjacent letters (TI): about f119–120.
   - Whole word recognisable, with the bottoms clipped: about f122.
   - Fully uncovered: about f128–129.

   All the letters arrive together, uncovered from the top down over about 12 frames, not letter by letter. What hides them is the top-step lip. The tread lines below it spread with parallax (f121–132), so it is real geometry. But the lip is a dead-level, featureless edge parallel to the frame, so INFERRED: at a glance it reads like a horizontal wipe.
6. **Supports.** There are no columns under the letters. The word sits on a low pale plinth (f138–168). The dark stepped towers at the frame edges, and two thin vertical sticks at the far left (f133–168, verify at full resolution), read as props or rigging rather than architecture.
7. **Final frame (f168).** The word is level and upright, with its vertical centre near mid-frame. It is centred horizontally to within about 2% of the width, slightly left. Spacing looks even, but kerning needs full resolution. The top of the plinth is visible, so the camera ends above the base, frontal, with no letter depth showing (OBSERVED). INFERRED: it reads as a flat title on a stage, not a monument, because the low angle is lost at the end.
8. **Continuity.** These are covered in issues 2–6: the near-stop at f35–48, the speed peak at f62–70, the kicks at f111/126/130, the tilt from f12 to f105, the start at speed and the late settle.

**Against the stated intent**
- **Low angle:** shown f1–110; gone by f138.
- **Stepped chamber:** the fins step in height, but the space reads as an open-sky corridor, not a chamber.
- **Procession:** f1–60 reads more as a turn toward the left wall than as travel forward.
- **Up a stair:** not shown; the stair reads as a wall at f80–120.
- **Complete word in one short moment over the top step:** mechanically yes. It comes as one unit over f116–129 as the camera clears the lip. Whether it feels like one moment, rather than a slow uncover with a long drift afterwards, must be judged at normal speed.

**Most important single problem:** From f80 to f120 the stair is a featureless grey wall filling the frame, so the "up a stair" beat, the depth and the sense of scale all collapse just before the reveal.
