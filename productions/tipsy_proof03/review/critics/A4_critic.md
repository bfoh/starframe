# Zero-context critic: Proof 03 candidate A (path A4), Workbench clay blocking

- **Source:** the `zero-context-critic` agent, 22 Nov 2026. It saw only `review/packs/A4/`. **This is AI critic evidence, not a blind test and not approval.**
- **Frame numbers:** "f N" is the local review frame. Global = N + 143.

## Production team verification of the checkable claims
| Critic claim | Check | Result |
|---|---|---|
| Head kick f 1–6, "gear change" f 27–41 (global 170–184), dip f 82–88 (global 225–231), step f 113–117 (global 256–260) | Plan: global 144–150: 1.94–1.95 H/s, 11.9–12.0 °/s. 168–186: 1.94–1.99 H/s, 12.0–12.5 °/s. 224–232: 2.36–2.30 H/s, 13.6–13.3 °/s. 254–262: 2.14–1.73 H/s, 11.3–8.3 °/s. All smooth; camera_qc found no kicks | **Not in the camera** (MEASURED). The pixel pan figure varies with what fills the frame (one plain slab in f 13–46). The global 144 start is mid-move by design (the shot continues from Shot 03) |
| One slab, seen slightly from above at close range, fills f 13–46; reads as a shelf, not monumental | Plan: pitch −13° to −10° over global 144–186; camera 1.5–2.5 H high; the T monolith is the nearest form at 4.3–5 H | **Consistent.** Looking down at the tops and cropping the bases are camera choices, so they can be changed cheaply (see the recommendation) |
| Passing shapes "13", "B", "5" (f 95–108, global 238–251) and a "double-stem T" (f 93–128) | Inspection frames global 236–270 (`review/KEYFRAMES_P03.png`) | **Consistent** with the frames. The I passes under the T's arm, and the T monolith's side wall is the same grey as the letters |
| T–I and S–Y look tighter at the end | Hero silhouette gaps at 960 px: T–I 14.0, I–P 18.0, P–S 9.0, S–Y 14.3 px | **Contradicted:** none touch. Spacing is uneven, as measured, and belongs to the wordmark decision (D-P3-2) |
| Horizon through the lower third of the letters | Hero frame | **Confirmed.** Composition and look-dev item (D-P3-5) |
| Flicker during the hold and diagonal streaks | Raw PNG change 0.3–2.1 grey levels per frame while the camera is within 4 mm of C | **Confirmed.** Cause SUSPECTED: Workbench sampling and shading on the triangulated, forced-perspective bevel faces (not tested) |

---

# Critic report (verbatim)

**What I looked at:** only these files in `review/packs/A4/`: `CRITIC_BRIEF.md`, `strips/strip_01.png`, `strips/strip_02.png`, `onion.png`, `motion.png`, `contact.png`.

**Limits:**
- Frame numbers are review frames 1–168.
- Frame numbers I took from `motion.png` are read by eye from the chart and could be off by about ±3 frames.
- The strip tiles are about 160 px wide, so small gaps and spacing can't be measured reliably.
- I did not judge lighting or materials. I can't play video, so anything about speed, smoothness or how a moment "lands" needs checking in `review.mp4` at normal speed.

## 1. Observed (frame by frame)
- **f1–12:** Close framing.
  - Left: a tall boxy block with a rounded tube or ring on its right side and a V or chevron shape on top.
  - Right: a long slab with a lip along its top edge.
  - Both sit on dark blue-grey bases.
  - The navy/black boundary is high in the frame, about 15–20% down at f1. We see the slab's top face as a thin light strip.
- **f13–46:** The slab moves left and passes in front of the block. From about f25 the tube and the V are mostly hidden; only a small notch shows. Contact sheet f16, f31 and f47 have almost the same layout: the slab fills about 60% of the frame width, centre-right.
- **f43–50:** An S curve enters at the top-left corner. This is the first identifiable letter.
- **f55–72:** A Y (V plus stem) appears behind the slab, upper right. The slab now reads as a T seen at an angle: a crossbar on a wide stem.
- **f62–65:** A thin vertical bar enters at the left frame edge and widens over the next frames. This is the I. It comes in from the edge; it does not pop in.
- **f73–92:**
  - The I is taller than the T crossbar (contact f92: the I and Y tops are above the T).
  - A P bowl shows to the right of the T from about f88.
  - All forms shrink and move toward the centre.
- **f93–108:** The forms overlap into combined shapes:
  - f93–96 reads roughly as "iPY"
  - f97–102 as "IB Y" / "I3 Y" (the I next to a "3" can read as "13")
  - f103–108 as "TP5Y", with the S partly behind the P
  - The T, I and P bases merge into one wide dark mass.
- **f109–120:** "TIPSY" starts to read, but the I sits under the right arm of the T crossbar, so the T looks like it has two stems.
- **f121–132:**
  - The word is centred and almost the same size as at the end.
  - The T and I are still touching or nearly touching (contact f122).
  - Between f121 and f133 only the T–I gap changes.
- **f133–168:** "TIPSY" is clean and still. Nothing settles or drifts that I can see in the strips.
- **`motion.png`, pan speed:**
  - Starts at 0 (f1 has no previous frame), about 4 by f3 and about 6.5 by f5–6.
  - Uneven 4–6 through f27.
  - Rises to about 11–12 between f27 and f41.
  - Stays at about 10–12 until about f108, with a dip to about 9.5 around f82–88 (matches VID-PAN-KICK 82).
  - Drops between f108 and f132, with a short flat step around f113–117. After that a slow creep below about 3 until about f132, then about 0.
- **`motion.png`, frame-to-frame change:**
  - Highest and jagged in f1–42 (alternating high and low every frame, peak about 0.0168 near f15).
  - About 0.008 from f42 to f120.
  - **Still not zero (about 0.002–0.008, with small spikes) during f133–168, even though pan speed there is about 0.**
- **`motion.png`, mean luma:** Peaks around f15–25, falls steadily to about f105, then stays flat.
- **`onion.png`:**
  - The trails run mostly sideways, with a ghosted S moving from the upper left down to its final place.
  - Large ghost blocks at the left and lower right come from the early frames.
  - A broad navy band shows the horizon moving down through the shot.
  - No overshoot: no form passes its final position and comes back.
- **Diagonal light streaks:** Lighter diagonal lines cross flat faces in some frames but not their neighbours.
  - On the slab front: e.g. f22–23, f29, f33, f40–41, f44–46, contact f47 and f77.
  - On the bases late in the shot: e.g. contact f122, and several frames in f121–160.

## 2. Inferred (my explanations, not verified)
- **Camera move:** Mainly a pull-back with a tilt up or slight descent. Evidence:
  - Everything shrinks and moves toward the centre.
  - The I enters from the left edge while the T moves left.
  - The horizon moves down from about 15% to about 53% of frame height.
- **Speed jump f27–41:** In a constant-speed pull-back, image speed should *fall* as distance grows. Here it rises about 2.5×, which suggests a real acceleration or a keyframe joint where the curve tangents don't match.
- **Dip at f82–88 and step at f113–117:** Either joints in the camera curve, or the pan estimator getting confused as the large T leaves and the I enters. Only the camera's own curves (e.g. a velocity plot) can tell these apart.
- **Change during the still hold:** Not caused by translation. Likely the flickering diagonal streaks (non-flat faces triangulated into a visible crease, or shading-sample noise) or sampling noise. I flag it only as a frame-to-frame continuity issue, not a material judgement.
- **Shapes fusing at f93–120:** T, I and P are the same grey, so their overlap edges disappear. This is partly a clay-stage limitation.
- **Weak sense of monumental scale:** Comes from camera height and framing, not light:
  - We look slightly down onto the top faces (horizon high).
  - The bases run out of frame, so we never see the forms meet the ground.
  - There is no scale reference.
  - Tight cropping makes the bevelled forms read as close objects (shelf, bench, machined parts).

## 3. Answers to "Questions for this round"

### Q1. Opening (f1–56)
- **OBSERVED:**
  - f1–12: three unexplained shapes — a block with a tube or ring, a V/chevron above it, and a ledge-like slab — with strong diagonal edges.
  - f13–46: one flat, evenly grey slab with a front skirt covers about half the frame. It reads as a table top, bench or cornice, and the composition barely changes (contact f16 / f31 / f47).
  - The tube and V, the only intriguing details, are mostly hidden from about f25.
  - The S at f47–50 is the first new event.
- **INFERRED:**
  - The forms are mysterious: nothing reads as a letter before about f47.
  - Interest is high only in f1–12. For about 1.4 s afterwards it is low: one plane, little change in layout, slow drift.
  - They do not read as monumental, because the camera looks slightly down at the top faces, there is no ground contact or scale reference, and the forms are cropped close. Better lighting won't fix this; the camera position causes it.
  - **Severity:** weakens (beat 1 of the intent).
  - **Smallest test:** show stills f1, f16 and f31 to someone with no context and ask "what is this, and how big is it?"; or re-block f1–46 with the camera below the T's top face (looking up) at 320×180 and compare.

### Q2. Depth
- **OBSERVED:**
  - f1–36: overlap (the slab passes in front of the block from about f13) and parallax (the slab moves faster than the block).
  - f1–77: perspective on the extruded side and top faces (converging slab edges).
  - f43–72: occlusion (S and Y come out from behind the T).
  - f62–96: parallax of the I sliding relative to the T; size difference (I and Y taller than T at f73–92, all equal by f133).
  - f97–168: the bases have different apparent widths and uneven spacing.
  - Depth reads clearly from f1 to about f92. It is weakest at f93–115, where the same-grey overlaps fuse. After about f130 only the bases still show depth.
- **INFERRED:** Ground contact, the strongest depth cue, is never shown because the bases run out of frame. That may be deliberate concealment.

### Q3. Camera
- **OBSERVED:**
  - One continuous move with no cut and no whip (peak about 12 %W/s).
  - Frame ranges to check:
    - **f1–6:** head kick. The shot starts mid-move (review f1 = global 144) and speed rises from about 4 to 6.5 in the first frames (VID-PAN-KICK 4).
    - **f6–27:** uneven slow drift, rippling between 4 and 6.
    - **f27–41:** gear change, speed up about 2.5×.
    - **f82–88:** dip of about 15–20% and recovery, a possible hitch (VID-PAN-KICK 82).
    - **f108–132:** fairly short slow-down with a flat step around f113–117.
    - **f121–132:** slow creep while the T and I separate.
    - **f133–168:** dead stop and hold, no settle.
- **INFERRED:** The speed-up at f27–41 may read as a second push rather than one move. The dip and the step may read as bumps, or they may be estimator artifacts. Whether the move looks deliberate and graceful must be checked at normal speed.
- **Smallest test:** plot camera world-space speed and angular speed for global frames 144–311, especially global 170–184, 225–231 and 256–260, and look for keyframe joints.
- **CAM-CROSSING (3.54, outside guide):** I can't tie this to anything in the frames. I see no camera passing through geometry and no near-plane clipping.

### Q4. Letter level
- **OBSERVED:**
  - **S:** from about f47–50 (top-left, cropped) to f72. Only partial curves during f85–102 (reads as "3"/"B"), "5"-like at f103–108, clean from about f109.
  - **Y:** from about f62–66, clear from f73 on.
  - **I:** a plain bar entering at f62–65. It reads as a pillar until the letters around it give context (about f73–92), is fused with the T at f93–128, and is separate from about f128–133.
  - **T:** f1–60 not identifiable as a T (reads as a slab). An angled T from about f62–77, clear from about f85, clean after about f128.
  - **P:** the bowl is visible from about f88 (contact f92), fused with the S at f95–108, clean from about f109–120. I *infer* the tube at f1–24 is the P bowl seen end-on.
  - Passing combined shapes: "iPY" f93–96, "IB Y"/"I3 Y" ("13") f97–102, "TP5Y" f103–108.

### Q5. Final composition (f140–168)
- **OBSERVED:**
  - **Centring:** horizontally within about 1% of frame centre (contact f168: word centre about x 1130 against tile centre 1134). Vertically about 49% from the top.
  - **Size:** the word is about 60% of frame width.
  - **Above and below:** empty navy above; five dark bases below, running off the bottom edge.
  - **Horizon:** the navy/black boundary runs through the lower third of the letters (contact f168: boundary at about y 508, letters about y 478–525). That puts a hard horizontal line through the word. Severity: polish.
  - **Base spacing:** uneven, grouped T | I P | S | Y. The I and P bases nearly touch and read as one double base, which makes the left-centre heavier.
  - **Letter spacing:** at this resolution the T–I and S–Y gaps (tops) look tighter than I–P and P–S. Verify by comparing the f168 silhouette with the approved logo.
  - Nothing reads as a numeral in the final word, and the S does not read as a 5 by f133.
- **INFERRED:**
  - The five bases could read as stilts, tally marks or a barcode, and the I plus its base reads as one long stroke.
  - Their uneven widths and gaps show that the "single word" is five things at different depths, which partly undercuts the resolve. Whether they should be visible is a Director decision. Severity: weakens.
  - **Test:** render f168 with the bases hidden and compare.

### Q6. Anything that breaks the illusion
- **OBSERVED:**
  - **No cut:** luma changes smoothly and there is no single large change spike.
  - **No popping:** the I enters at the frame edge (f62–65); the S, Y and P come out from behind the T or the frame edge.
  - **No real shape change:** apparent changes are perspective on extruded forms.
  - **Possible interpenetration (f93–120):** the I and T merge into one same-grey block (double-stem T), and the T, I and P bases merge (f97–102).
  - **Flicker:**
    - The diagonal streaks come and go between neighbouring frames.
    - Frame-to-frame change stays non-zero throughout the still hold (f133–168), and the change curve zigzags frame to frame across the whole shot.
- **INFERRED:**
  - The merging is likely the same clay value hiding occlusion edges (severity: polish at clay; test: a per-object ID or outline pass over f93–120).
  - The flicker may show as shimmer at speed (severity: polish now, but it carries forward if the cause is the geometry; test: difference f150 against f151 and view the base meshes in wireframe).

## 4. Against the stated intent
- **"At first mysterious monumental architecture" (f1 to about f46):**
  - *Mysterious:* shown. No letter is readable before about f47.
  - *Monumental:* not shown. The camera looks down, there are no scale cues, and the forms are cropped close.
  - *Architecture:* partly. A ledge or cornice, a pipe and a gable-like V; the slab mostly reads as furniture.
- **"Then a concealed relationship" (about f47–110):** Shown. The letters sit at clearly different depths and do not form a word. Two caveats:
  - Single letters (S at f47, Y at f62) say "these are letters" early.
  - The passing "13"/"B"/"5" shapes at f95–108 are Director's call.
- **"Finally one moment where five separate forms resolve into a single word" (about f103–133):**
  - In the strips the word builds up over about 30 frames (about 1.25 s) while the camera slows. The T and I stay fused until about f128, and the word is clean at about f133, when the camera stops. That is a settle-in, not a single click.
  - Whether it lands as "one moment" must be judged in `review.mp4` at normal speed.
  - In the resolved frame the five bases stay visibly separate and unequal.
- **Rough timing:** mystery about 1.9 s, relationship about 2.7 s, resolve about 1 s, hold about 1.5 s. Whether the hold feels too long or dead needs normal speed.

## 5. Most important single problem
For about the first 2 s (f1–46) one flat slab, seen slightly from above at close range, fills the frame and drifts slowly with almost no change in layout, so the opening reads as a close-up of a shelf or bench rather than the mysterious monumental architecture the intent asks for.
