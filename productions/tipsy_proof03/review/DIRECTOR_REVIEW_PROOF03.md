# OFFICIAL TIPSY TV: Proof 03, "The Convergence", Director review package

Prepared 22 Nov 2026, in answer to the Director's review of Proof 02
(`notes/DIRECTOR_PROOF03_CONVERGENCE_2026-11-22_verbatim.md`).

**Nothing here is approved.** Every item is a proposal or evidence. Evidence labels:

| Label | Meaning |
|---|---|
| MEASURED | by a script |
| OBSERVED | seen in frames |
| INFERRED | an explanation |
| VERIFIED | cause reproduced by a test |

AI critic notes are evidence only. **The human blind test has not been run** (kit ready, §2 item 4b).

What was preserved, not done and spent:
- v5 and v6c are untouched.
- No Cycles frame was rendered, and no paid generation was used.
- No candidate was selected or completed.
- Every preview is Workbench, under the Director's instruction: "Use low-resolution Workbench or simplified EEVEE previews for the next stage."

## 1. Watch first (normal speed)
1. `review/previews/P03_ABC_side_by_side.mp4`: A | B | C together, 7 s, with a global frame counter.
2. `review/previews/P03_A_clay_640x360.mp4`, `P03_B_…`, `P03_C_…`: each candidate full frame.
   - The same clips with a caption band: `review/packs/{A4,B4,C4}/review.mp4`.
3. `review/KEYFRAMES_P03.png`: eight inspection frames per candidate.
4. `review/paths/PATH_COMPARISON.png`, then `review/silhouette/SILHOUETTE_COMPARISON.png`, then
   `review/portal/PORTAL_LEADIN_STUDY.png`.

## 2. The ten deliverables (§9 of your message)
| # | Deliverable | File(s) | Status |
|---|---|---|---|
| 1 | Candidate A blocking preview | `review/previews/P03_A_clay_640x360.mp4`, `review/packs/A4/` | done |
| 2 | Candidate B blocking preview | `review/previews/P03_B_clay_640x360.mp4`, `review/packs/B4/` | done |
| 3 | Candidate C blocking preview | `review/previews/P03_C_clay_640x360.mp4`, `review/packs/C4/` | done |
| 4 | Comparison of the three camera paths | `review/paths/PATH_COMPARISON.png`, `review/previews/P03_ABC_side_by_side.mp4` | done |
| 4b | Blind test kit for people | `review/blind_kit/` (PROTOCOL, 3 neutral files, response sheet) | ready, **not run** |
| 5 | Letter placement at different depths | `review/depth_study/DEPTH_STUDY_{A,B,C}.png`, `review/paths/{A,B,C}/study_*.png` | done |
| 6 | One hero frame per candidate | `review/hero/HERO_{A,B,C}_wb_clay_960x540.png`, `HERO_FRAMES_ABC.png` | done |
| 7 | Projected silhouette vs the intended upright wordmark | `review/silhouette/SILHOUETTE_COMPARISON.png`, `silhouette_p03.json`, `{A,B,C}_silcmp.md` | done |
| 7b | Clean proposed upright wordmark (§3) | `review/wordmark/PROPOSED_UPRIGHT_WORDMARK.png`, `C2_PROPOSED_UPRIGHT_WORDMARK_clean.png` | done, for your decision |
| 8 | Strengths, weaknesses, feasibility | §5 below | done |
| 9 | Preview render time and cost | §8 below, `stages/wb/render_cost.json` | done |
| 10 | Recommendation | §9 below | done |

## 3. How the illusion is built: projection mathematics, not depth staggering
**Hero viewpoint C.**
- One position: (0, −152, 10) m. The camera is level, 40 mm, and its height equals the word's mid-height.
- The reference word is the C2 upright wordmark with a 20 m cap.

**Placing each letter.**
- Each letter is scaled about the camera centre by its own factor k: X = C + k (X_ref − C). This is a central homothety.
- From C the image is identical for any k. So each letter can be placed at any depth: k × 155 m away and k × 20 m tall.
- From C all five still compose the exact word.
- MEASURED projection error: ≤ 4.4e-7 tan units in all three layouts.

**Forced-perspective solids.**
- Each letter's body is extruded along the rays from C, not straight back.
- From C only the front is visible, whatever the depth. MEASURED: **0 side or back pixels** in every hero frame.
- That avoids the side walls that closed the T–I gap in Proof 02.
- From anywhere else, each letter is a long monolith whose cross-section is the letter. That is the "mysterious
  architecture". Verticals stay vertical; tops and bottoms slope by at most 3.8°.

**What it does not guarantee.** Your note was right ("Do not assume that depth staggering alone guarantees the desired
visual illusion"):
- A camera offset Δ from C moves letter k by Δ(1 − 1/k). Near and far letters slide apart, change order, overlap and
  change apparent size. They line up only close to C.
- Whether a viewer reads letters, or the word, before then depends on the path:
  - how obliquely the fronts are seen;
  - what occludes them;
  - how fast the last approach is.
- That is what the three studies test.

**The hard constraint.** After convergence the camera may only rotate or zoom about C. Any translation breaks the word
(§7).

## 4. The three studies (MEASURED unless marked)
| | A, Depth Convergence | B, Architectural Occlusion | C, Monumental Lateral Reveal |
|---|---|---|---|
| Depth factors k (T I P S Y) | 1.0, 2.7, 1.55, 3.4, 2.05 | 0.62, 1.55, 0.78, 2.05, 0.66 | 1.0, 2.3, 1.12, 2.6, 1.0 |
| Real cap heights | 20 / 54 / 31 / 70 / 41 m | 12 / 31 / 16 / 42 / 13 m | 20 / 46 / 22 / 53 / 20 m |
| Distance from C | 155–519 m | 96–313 m | 155–397 m |
| Path | high left flank, orbit and descent (64° turn) | low inside the colonnade, back through the piers, slide, then rise 1.5 H | low right flank, lateral truck and rise (48° turn) |
| Path length / top speed | 11.3 H / 2.45 H/s | 8.4 H / 1.95 H/s | 9.0 H / 1.94 H/s |
| Peak view rotation | 13.7 °/s | **6.9 °/s** | 12.1 °/s |
| Minimum clearance to geometry | 4.25 H | 0.58 H | 4.71 H |
| Letters recognisable 144–199 (proxy: ≤ 1 letter) | 56 of 56 frames | 56 of 56 frames | 19 of 56 frames |
| First frame with ≥ 2 / ≥ 3 letters recognisable (proxy) | 211 / 214 | 237 / 250 | 163 / 168 |
| Letter-order inversions, 200–249 (median) | 4 | 2 | 2 |
| Far/near distance ratio on screen before recognition (median) | 4.2 | **5.9** | 3.8 |
| Proxy recognition → convergence (E ≤ 0.01) | 261 → 276 (15 frames) | 269 → 278 (9) | 267 → 276 (9) |
| Camera at C (within 2 cm) | from 283 | from 283 | from 282 |
| camera_qc | PASS; CAM-CROSSING 3.5 s (guide 7 s) | PASS | PASS; CAM-CROSSING 4.0 s (guide 7 s) |
| video_motion | PASS; pan kicks flagged at 147, 225 | PASS; pan 25.7 %W/s at the pier pass; kicks 226, 227, 254, 257 | PASS; pan 14.8 %W/s; kick 162 |
| media_inspect | PASS (168 frames, 24 fps, 640x360) | PASS | PASS |

Notes on the table:
- **"Proxy recognition"** is when all five letters are in frame, face the camera within 60°, are ≥ 70 % visible in
  the ID pass, are in order, and are aligned within 0.35 cap. It is a geometric proxy; only the blind test measures
  people.
- **The pan kicks are not in the camera.** Every flagged range was checked against the camera plan. Rotation and speed
  are smooth there; camera_qc found no kicks. The pixel estimator reacts to frame content, for example one uniform slab,
  or near and far layers moving in opposite directions (`review/critics/*_critic.md`, verification tables).

**Zero-context critic readings** (OBSERVED; strips only; not blind, since the end frames are in the same strips):

| | A | B | C |
|---|---|---|---|
| First letter identified | ~global 190 (S); the opening reads as unexplained slabs | 144: an S is legible from the first frame | 144: a Y fragment in frame 1; S by ~160, P by ~168 |
| Whole word legible | starts ~252, clean ~276 | ~271–273, clean ~276 | ~268–271, clean ~276 |
| How the resolve looks | "a settle-in, not a single click" (~1.25 s) | "letters sliding into gaps" (~0.9 s) | "builds up in stages" (~1.5 s) |
| Passing shapes | "13", "B", "5", a double-stem T (global 236–271) | "$": a near pier crossing the far S (255–267) | "$" / "¥": S over Y (246–263) |

## 5. Strengths, weaknesses and feasibility
### A, Depth Convergence
**Strengths**
- The only study with a real mystery phase.
  - Critic: "nothing reads as a letter before about f47" (≈ 1.9 s).
  - The opening shows monolith ends: P's bowl seen end-on as a tube, Y's V, the T slab.
  - Proxy: ≤ 1 letter until 211.
- Depth layers read clearly, because sizes differ 3.4× (S 70 m vs T 20 m).
- Most letter-order scrambling (median 4 inversions).
- The word is never readable early.

**Weaknesses**
- The camera looks down (−13° to −7°) at close range, so the opening slab "reads as a shelf or bench", not monumental.
  The bases run out of frame and there is no scale cue. This is a camera choice and cheap to change.
- Fastest rotation of the three, a near-constant 12–13.7 °/s for 4.5 s. Probably too brisk for "deliberate" grandeur;
  needs normal-speed viewing.
- Passing shapes "13" / "B" / "5" around 238–251.
- The T and I fuse into a "double-stem T" until ~271. In clay the same grey hides occlusion edges; lighting would
  separate them.
- Widest resolve (15 frames on the proxy; ~1.25 s observed).

**Feasibility**
- High. Most clearance (≥ 4.25 H); simplest geometry (no near pass).
- The opening can be re-blocked lower and looking up at no cost.

### B, Architectural Occlusion
**Strengths**
- Most graceful camera: rotation ≤ 6.9 °/s.
- Strongest depth contrast (median on-screen far/near ratio 5.9).
- Narrowest proxy resolve (9 frames).
- The most architectural route. It travels through the colonnade, looking up between overhanging monoliths, then rises
  into the word, as your brief describes.

**Weaknesses**
- The S is legible from the first frame (critic: "the letter gives the game away at once"). INFERRED fix: start with the
  S occluded or cropped.
- The near pier passes the lens fast: its edge sweeps ≈ 5 % of the frame width per frame for 4 frames (global 200–204).
  With no motion blur it can strobe.
- A near pier crossing the far S reads as "$" (255–267). The depth order is correct (MEASURED); it is the reading that
  is the risk.
- Its near letters stand only 96–119 m from C, and the path keeps within 0.58 H of geometry.
- Its middle beat was read as plain letters (P and Y, then T, in reading order). The relationship is less concealed
  than in A.

**Feasibility**
- Good, but the most sensitive to blocking changes: its tight clearances depend on pier design (D-P3-4).

### C, Monumental Lateral Reveal
**Strengths**
- Clearest parallax: the far I and S slide behind and across the near T P Y (order P Y S, then TIPSY).
- Steady and slow rotation, smallest angular acceleration (4.8 °/s²).
- The resolve is a cohesive overlap change, not a left-to-right reveal.

**Weaknesses**
- Letters are readable almost throughout. Proxy: ≥ 2 letters from 163; median 3 letters recognisable over 144–249.
- Critic: "the shot never has a 'mysterious architecture' phase".
- "$" / "¥" (S over Y) around 246–263.
- The resolve is spread over ~1.5 s.

**Feasibility**
- High (clearance ≥ 4.7 H), but mystery would need a different opening, which would make it closer to A.

### Exploratory test (not a candidate): slanted "anamorphic" letter faces
- Each letter's end face was tilted 27–58° about the camera rays. The image from C is unchanged: MEASURED IoU 0.9972,
  0 side pixels.
- Result, OBSERVED (`review/exploratory/ANAMORPHIC_FACE_TEST_C.png`): along C's path, P, Y and S stay readable. Only
  their shading changes.
- At the hero frame the tilted faces shade unevenly, which would fight a consistent silver-white finish.
- Not recommended. Disguise has to come from edge-on views, occlusion or cropping.

## 6. Your seven tests (§5), as far as they can be answered without the human blind test
| Test | A | B | C |
|---|---|---|---|
| 1 Opening visually interesting | partly. Mysterious, not yet monumental (camera looks down, close crop) | partly. Canyon framing, but a legible S | weak. Letters from the first second |
| 2 Depth layers apparent | yes. Sizes 1–3.4×, receding ends | yes. Strongest (ratio 5.9), overlaps, piers passing | yes. Opposite-direction parallax |
| 3 Camera graceful | smooth curves (camera_qc PASS); rotation 12–13.7 °/s may be brisk | smoothest (≤ 6.9 °/s); one fast near-pier pass | smooth; 12 °/s opening |
| 4 TIPSY unreadable before convergence | proxy yes until 261; critic: word "starts to read" ~252 | proxy yes until 269; critic ~271 | proxy yes until 267; critic ~268 |
| 5 Narrow recognition interval | 15 frames (proxy); ~1.25 s observed | 9 frames; ~0.9 s observed | 9 frames; ~1.5 s observed |
| 6 Hero balanced | identical in all three: IoU 0.9972; centred to 0.1 %; margins 19.0 / 19.2 % | same | same |
| 7 Leads into the portal logo | same for all three: zoom and lens shift about C (§7) | same | same |

**For all three, test 4 is unanswered for people.** The blind kit (`review/blind_kit/PROTOCOL.md`) gives each viewer one
sequence, neutral names K, L, M, with the key kept separately. About 15 viewers cover all three.

## 7. Hero composition, portal lead-in, supports, horizon
**Hero and brand (§3), MEASURED at 960x540** (`review/silhouette/`)

| Requirement | Result |
|---|---|
| Silhouette match | SIL-IOU 0.9972, BOUNDARY-P95 0 px, PRECISION 0.9992, RECALL 0.9981 (PASS) against the intended upright wordmark projected from C |
| Fit per letter | IoU T 0.994, I 0.997, P 0.998, S 1.000, Y 0.997 |
| Consistent projected proportions | flat-topped letters (T I P Y) are equal in projected height (spread 1.000); no letter is oversized |
| No touching | outline gaps T–I 0.100, I–P 0.131, P–S 0.062, S–Y 0.106 cap (14 / 18 / 9 / 14 px) |
| Not italic, upright | stems at most 0.09° |
| I unlike the numeral 1 | one rectangle (4 points, area/bbox 1.00, 0.215 × 1.0 cap), no flag, no foot |
| Centred and balanced | word 61.9 % of the frame width, centre offset −0.1 % |

- Spacing is uneven (I–P widest, P–S tightest). It is the wordmark's own spacing, not an alignment error.
- Changing it is your decision (D-P3-2).

**Proposed upright wordmark** (`review/wordmark/PROPOSED_UPRIGHT_WORDMARK.png`)
- C2 differs from the approved raster:
  - upright, not italic;
  - 4.2 % wider;
  - heavier I and T bar;
  - smaller P counter;
  - more open T–I and I–P.
- The sheet shows the approved concept (unchanged; sha256 verified), A0 (its letterforms made upright) and C2 side by
  side, with the numbers.
- C2 is only the target of these studies. **The brand master is not replaced.**

**Portal lead-in** (`review/portal/PORTAL_LEADIN_STUDY.png`)
- The camera stays at C. Zooming 40 → 22.7 mm with a lens shift of x +0.0655 places TIPSY where it sits in the approved
  concept. MEASURED word box: x 0.258–0.609 against 0.259–0.610 of frame width.
- So Shots 06–08 can reach the logo composition without breaking the convergence.
- The OFFICIAL line, the frame and the TV mark would be built by script and placed at any depth with the same
  mathematics. Not built yet.
- The planned "pull back" in Shot 07 has to become this zoom; a true dolly would split the word again.

**Supports** (`review/portal/SUPPORTS_QUESTION.png`)
- In the hero frame the I and P piers fuse into a double column, which all three critics noticed.
- In the zoomed frame the five piers end at different heights. That exposes the depth trick.
- Options:
  - letters floating (shown);
  - piers fading into navy atmosphere;
  - piers redesigned as one architectural base, by the same projection.

**Horizon**
- With a level camera at mid-word height, the far ground edge runs through the lower letters. All three critics noticed.
- At look-dev, atmosphere can hide it, or C can sit higher and look down with a lens shift. The construction allows
  either.

## 8. Render time and cost
- **This proof:** 46 Workbench jobs, 1,885 frames, **261 s of render time in total**, plus about 3–5 s of Blender start-up
  per job. MEASURED from render logs (`stages/wb/render_cost.json`).
- **Each delivered 7 s preview:** 168 frames at 640x360 in about 23 s (0.127 s per frame); the ID pass for measurement
  about 8 s.
- **Hero frames:** about 3.5 s each at 960x540.
- **Iteration:** a full candidate re-plan, re-render and re-measure (plan, every-6th-frame clay, every-2nd-frame ID,
  metrics) took about 5–8 s of render per job, with all jobs run in parallel. Wall time was not timed separately.
- **For comparison:** Proof 02's four Cycles proofs took about 12,370 s (3.4 h).
- **Where the time went:** the cost of this proof was design and measurement, not rendering.
- **Load:** all jobs ran under `nice -n 19` beside the running Blender (PID 23142); nothing was stopped or paused.

## 9. Recommendation for your review
**A, Depth Convergence, is the strongest base.**
- It is the only study that delivers the first beat of your note, "At first: mysterious architecture". No letter is
  readable for about 2 s; the opening is monolith ends and slabs.
- It has the most scrambled middle (letters at 1–3.4× scale, out of order) and the most clearance.
- Its weaknesses are camera choices, cheap to change:
  - the downward look;
  - the close crop;
  - the brisk, constant turn.

**What B does better.**
- Its low, upward-looking, slow camera (≤ 6.9 °/s) reads as more monumental and more graceful.
- Its resolve is the narrowest.

**What none of the three achieves yet: the single moment of recognition.**
- MEASURED: the alignment error falls continuously over the last 15–30 frames of the approach.
- OBSERVED: all three critics described a settle-in of about 1–1.5 s, not a click.
- INFERRED: with a camera that eases into C, a sharper moment has to come from occlusion. A near monolith or architectural
  edge would cover the last part of the approach and clear the moment the letters align.

**Proposed next step, only if you approve the geometry and camera concept.** Cheap Workbench tests, no look-dev:
1. A with B's camera language: low and rising, looking up, slower (≤ 8 °/s), wider framing that includes scale.
2. An occlusion reveal in the last ~0.5 s.
3. Floating or fog-faded supports.
4. Run the human blind test on whichever versions you choose.

I have not started any of this. I have not selected or completed a candidate.

## 10. What is weak or unproven (self-critical)
1. **Readability is unproven for people.** The proxy and the AI critics are not a blind test; the kit is ready, not run.
2. **Every letter reads as a letter as soon as its front is in view.** Only A's flank opening hides them. The tilted-face
   test did not help.
3. **No study yet has a one-moment recognition** (§9).
4. **Workbench shimmer.** The hold changes 0.3–2.2 grey levels per frame with a still camera. Cause suspected:
   Workbench sampling. It is a preview artefact, not motion, but it will be visible in the files.
5. **Clay hides occlusion edges.** Same-grey overlaps fuse (A's double-stem T). Lighting will change readability in
   both directions.
6. **The piers are placeholders.** They show the trick in wide frames and fuse under I/P.
7. **The paths were designed in about four iterations each.** These are first proofs of the mechanism, not choreography.
8. **Lighting is untested:** no light, no EEVEE, no material. The §6 lighting brief has not been tried, as instructed.
9. **The 7 s slot is unchanged.** Recognition lands at 10.9–11.4 s globally (proxy 261–269; critics 268–273). That matches the earlier brief ("at
   approximately 11 seconds"), but the slot itself is a past decision you can change.

## 11. Warner Bros. reference (§7): craft principles, nothing copied
Principles taken from your list, and where each candidate stands:
- **Monumental scale.**
  - In the studies: real sizes of 12–70 m letters at 96–519 m.
  - Missing so far: a scale cue, ground contact and an upward camera. B looks up; A looks down.
- **Deliberate choreography.**
  - Each path is one continuous, measured move with no cut (camera_qc PASS ×3).
  - A and C turn briskly; B's pace is closest to deliberate.
- **Atmospheric grandeur.** Not addressed: clay blocking. To come at look-dev, with navy separation rather than
  darkness.
- **Resolved 3D form.** The monoliths are real solids, bevelled, with exact fronts from C.
- **Controlled anticipation, then a powerful recognition moment.** Anticipation is present in A. The moment is the
  open problem (§9).
- **Not used:** no shield, studio lot, clouds, WB camera move or music. Our device is the convergence.

## 12. Decisions for you
| ID | Decision | Options / proposal |
|---|---|---|
| D-P3-1 | Geometry and camera concept for development | A (recommended base), B, C, or a hybrid (A + B camera language + occlusion reveal) |
| D-P3-2 | Convergence wordmark | approve C2 as the upright target, ask for respacing (I–P widest, P–S tightest), or use A0 (the approved letterforms made upright). The brand master stays unchanged in every case |
| D-P3-3 | Run the human blind test | `review/blind_kit/`, one sequence per viewer, about 15 viewers |
| D-P3-4 | Supports | floating letters, fog-faded piers, or a designed common base |
| D-P3-5 | Horizon and hero height | keep level at mid-word (horizon in the letters) or raise C and look down with a lens shift |
| D-P3-6 | Passing symbol shapes ("$", "13", "5") during the approach | accept as part of the concealment, or design paths and supports so no vertical crosses the S |
| D-P3-7 | End of shot | zoom and lens shift about C into the portal composition (proved in Workbench) instead of a pull-back |
| D-P3-8 | Next stage | further Workbench tests (§9) before any EEVEE look-dev, or a different direction |

To proceed, the next stage needs your own words for D-P3-1 (and D-P3-2 if the wordmark changes). Nothing will be
rendered in look-dev before then.
