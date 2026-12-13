# OFFICIAL TIPSY TV — Proof 04 "The Revelation Chamber": Director review package

22 Nov 2026. Workbench grey-clay blocking only (640x360; heroes 960x540). **Nothing here is approved.** Nothing has been
selected. AI critic notes are evidence, not approval, and the critics were NOT blind (they saw the word).
Labels: **MEASURED** = computed from scene data or renders; **OBSERVED** = seen in frames (critic or me); **INFERRED** =
a reading; **VERIFIED** = a cause reproduced by a test.

## What to watch first (normal speed)
1. `review/previews/P04_A123_side_by_side.mp4`: A1v2 | A2v2 | A3v2 at the same time (the delivered round, v2).
2. `review/previews/P04_A1v2_clay_640x360.mp4`, `P04_A2v2_...`, `P04_A3v2_...`: each journey alone, 7 s, 24 fps.
3. `review/packs/A*v2/compare.mp4`: v1 | v2 of each variant (what the second round changed).
4. `review/hero/HERO_A1v2_A2v2_W4v2.png`, `HERO_A3v2_W5v2.png`: the final frames at 960x540.
Earlier round, superseded: `P04_A123_v1_side_by_side.mp4`.

## The three variants in one paragraph each
- **A1v2 Integrated Sculpture.** Foundations redesigned (§5 method A). All five letter feet lie on one plane through the
  hero viewpoint, so a single ground carries every letter at its own depth with no support. Seen from the viewpoint, that
  ground is edge-on. The camera opens under the T's beam on the left flank and comes round to the front. The word
  assembles by convergence only, with no occluder: this is the control.
- **A2v2 Occlusion Reveal.** The same world. The opening is under the T beam, with the ascent stair's stepped profile and
  distant stepped masses. The camera drops into the chasm beside the back stair, climbs it, and rises over the forecourt lip
  5 m in front of the viewpoint. The lip hides the whole word, then clears it all at once.
- **A3v2 Camera Chamber.** Refined spacing: k = T 1.00, I 2.10, P 1.35, S 2.50, Y 1.70, against A's 1.00 / 2.70 / 1.55 /
  3.40 / 2.05. A low procession up a 77-step stair between stepped, finned chamber walls, then a rise over the top step.
  The letters are never seen before the reveal.

## §10 evaluation per variant (v2, global frames 144–311)
| | A1v2 | A2v2 | A3v2 |
|---|---|---|---|
| Path length / max speed (MEASURED) | 13.1 H / 2.57 H/s | 11.8 H / 2.86 H/s | 7.0 H / 1.65 H/s |
| Max view turn rate (MEASURED) | 18.5°/s (f214) | 26.7°/s (f240) | 15.2°/s (f157) |
| Min clearance to geometry (MEASURED) | 1.3 m | 1.7 m | 2.0 m |
| Pixel pan speed, VID-PAN-SPEED (MEASURED; studio guide 14.3 %W/s) | 39.8 WARN | **152.2 WARN** (foreground pass over the back-stair edge, global f217–222) | 27.0 WARN |
| First single letter readable (proxy, MEASURED) | f190 (OBSERVED by critic: Y about f222) | f155 (the T beam at 59° obliquity; critics: none until the reveal) | **f267** |
| Earliest recognisable partial word (≥ 2 adjacent letters aligned, MEASURED) | f257 (critic OBSERVED "PY" f229–231, false word "TBY" f240–251) | f280 | f270 |
| First confident TIPSY (proxy word_ok, MEASURED) | f264 | f280 | f271 |
| Recognition interval | gradual, letter by letter (critics OBSERVED) | occluder clears the word 10 %→90 % in **8 frames = 0.33 s** (f273–281) | **12 frames = 0.50 s** (f260–272) |
| Partial word → whole word (MEASURED) | 7 frames, after about 1.4 s of single letters | 0 frames | 1 frame |
| Alignment error at recognition, E (cap heights, MEASURED) | 0.18 | 0.021 | 0.013 |
| Exact alignment, E ≤ 0.01 (MEASURED) | f280 | f287 | f275 |
| Hero reached, within 0.02 m (MEASURED) | f287 (hold 1.0 s) | f300 (hold 0.5 s) | f292 (hold 0.8 s) |
| Final silhouette fidelity (studio SIL-*, MEASURED) | IoU 0.9961, boundary p95 0 px, precision 0.9992, recall 0.9969: PASS | identical hero | identical hero (same C, letters, lens) |
| Side or back pixels visible at hero (MEASURED) | 0 | 0 | 0 |
| Word centre offset / side margins (MEASURED) | (−0.1 %, −0.2 %) / 19.0 % and 19.2 % | same | same |
| Supports distracting? | No columns under the letters (OBSERVED). Critics read a pipe, a "radiator" and a post (letter bodies and walls seen side-on) as props | No columns. Critic: a "thin pale post" at the left edge in the hold (the edge of a distant flank tier) | No columns. Critic: "thin vertical sticks" at the left (fins) |
| Hero word stable? | Yes: static from f287; post-move error 0 | Yes from f300, but only 0.5 s of hold | Yes from f292 |
| Preview render, Workbench (MEASURED) | clay 18.4 s + ID 9.6 s | 18.6 s + 9.8 s | 27.8 s + 17.5 s |

Proxy thresholds: a letter counts as readable when ≥ 85 % of it is in frame, it faces within 60°, and ≥ 70 % is
visible in the ID render. A word counts when all five do, in order, with displacement ≤ 0.35 cap and size spread ≤ 1.35.
The partial-word count needs ≥ 2 adjacent letters, each readable and in place. These are proxies; the human blind test
decides recognition (see below).

## What the measurements and critics agree on
- **The recognition mechanism works in A2 and A3 (MEASURED + OBSERVED by all four reveal critics).**
  - The occluder is real geometry. It is the back edge of the forecourt, which is the top step of the climb, 5 m in front
    of the hero viewpoint and 0.54 m below the eye.
  - The steps below it show parallax ("so it is physical": A3 critic).
  - All five letters appear together, uncovered top-down.
  - A2's 0.33 s and A3's 0.50 s are inside the requested 0.3–0.5 s.
  - The geometry is drawn in `review/diagrams/REVEAL_GEOMETRY.png`. The reveal band is fixed by two lines through the lip:
    the word is fully hidden above the line of slope 0.211 and fully visible below the line of slope 0.079. The speed at
    which the camera crosses that band sets the interval.
- **A1 does not solve §2's recognition problems (OBSERVED by both A1 critics).**
  - Letters read as letters long before the word.
  - A false word, "TBY", appears where P covers S.
  - This is inherent to convergence-only reveals from a frontal approach. A1 is the control that shows what the occluder
    adds.
- **The world does not yet feel immense (OBSERVED by all six critics, in both rounds).**
  - They describe it as "tabletop model", "a few blocks on a plinth" and "open-sky corridor".
  - There are no objects of known size, and the sky is flat.
  - Specific frames:
    - A3v2, global f223–263: the stair face fills 70–85 % of the frame and reads as a grey wall.
    - A2v2, global f252–271: a banded wall under empty sky.
- **The final frame still reads as "a flat title" (OBSERVED, all six critics).** The second round added a frame-wide fine
  stair, so the critics no longer see a "pedestal", and added distant stepped masses on both sides. Neither removed this
  reading. My assessment (INFERRED) follows.
  - From the recognition viewpoint every surface that carries a letter is edge-on, and the letters are designed to read
    flat. That is the anamorphic construction itself.
  - At the hero, monumentality can only come from what surrounds the word (stair, masses, lens) and from the journey before.
  - The lens tests in §7 show that a wider lens about C adds context at zero alignment cost.
- **The lip may read as a "wipe" at a glance (INFERRED by three critics).** Its edge is perfectly level, featureless and
  parallel to the baseline. In clay with flat sky, nothing distinguishes it from a matte edge except the parallax below it.

## Verification of critic motion claims (against the camera plans)
| Claim | Variant | Result |
|---|---|---|
| "cut / letters switch on with a keyframe" at local f129 | A2v2 | **REFUTED**. Camera steps fall smoothly, 0.89 → 0.32 m/frame, over global f262–280. The detector reacted to the word and the flank tops clearing the lip together. |
| "camera's vertical direction reverses" | A2v2 | **REFUTED**. Height rises monotonically over global f240–300; the frame moves because pitch eases 17° → 0°. |
| "camera nearly stops" at local f35–48 | A3v2 | The camera does not stop: 24–29 m/s, MEASURED. The image barely changes (forward travel toward distant geometry while yawing). It is a real perceptual stall with a different cause. |
| A2v2 whip at local f74–80 | A2v2 | **CONFIRMED** in the plan: about 30 m/s while passing 5 m above the back-stair edge. Not fixed in this round. |

## §5 Foundation study (`review/FOUNDATION_STUDY.png`; same letters and A1 camera, only the support method changes)
- **A, integrated ground (plane through C):**
  - No supports anywhere.
  - Invisible at the hero by construction (VERIFIED by silhouette).
  - During the journey the letters read as standing on one plaza (OBSERVED). This is used in all three variants.
- **B, individual foundations hidden at the hero:**
  - Hidden at the hero by the stair's top edge.
  - During the journey the dark foundation blocks under each letter read as plinths or columns (OBSERVED). This is the
    pillar problem of Proof 03 again. Not recommended.
- **C, bodies extended to one rear plane and cantilevered from a rear mass:**
  - Invisible at the hero.
  - During the journey the near letters become very long beams; the T body is 420 m long (MEASURED gain 2.76). They read
    as huge plain slabs (OBSERVED), and the cantilever is dramatic only from far away.
  - Worth keeping as a vocabulary for the opening, not as the main support.

## §7 Post-reveal study (`review/post_reveal/POST_REVEAL_STUDY.png`, `TOLERANCE.png`)
- **1. Hold.** Error 0. It works in all variants.
- **2. Micro-move (MEASURED).** Alignment error E, in % of cap height per metre of offset from C:
  - lateral 1.0 %/m;
  - vertical 1.25 %/m;
  - dolly along the view axis only 0.28 %/m.

  With a proposed tolerance of E ≤ 1 % (the Director's figure to set):

  | Move | Allowed range | Measured example |
  |---|---|---|
  | Push-in or pull-out along the axis | ±3.5 m | 3 m → 0.71 % |
  | Lateral | ±1.0 m | 1 m → 0.89 %; 3 m → 2.64 % |
  | Vertical | ±0.8 m | 2 m rise → 2.13 % |

  A slow push-in is the most tolerant move.
- **3. Lens change about C.** Error 0 at any focal length, because a rotation or zoom about C keeps the image exact. The
  lens tests re-centre the word with lens shift.
  - 35 mm and 30 mm add the stair, the chamber walls and the distant masses around the word. In A3v2 at 30 mm the walls
    become tall framing masses (OBSERVED).
  - To make the word fit the concept frame's TIPSY box (x 0.259–0.610) by lens alone would need about **23 mm**, a 1.74×
    widening. Per your instruction this is **not** proposed by default.
  - Suggested, for your decision: a modest 40 → 32–35 mm breathe during the hold. Then hand the rest of the scale change
    to the next sequence's transition into OFFICIAL, the red TV component and the portal.

## §11-7 Critical assessment of architectural sophistication (my reading, INFERRED)
- **What is real:**
  - One coherent rule underlies the place: all letter feet, the plaza and the stair's top edge are tied to the plane
    through the viewpoint.
  - The occluder is a physical part of that architecture: the stair you climb.
  - The chamber walls and flank masses are dimensioned in I-stem modules, and their inner faces are placed by their
    angle from C. They frame the word without touching its silhouette.
  - The letter bodies are the architecture of the opening (the T beam, the ribbed P/Y/S bodies).
- **What is weak:**
  - Every element is a box or a box-stair. There is no curvature or variation in profile, and no elements at human
    scale.
  - Grey clay with uniform values and flat sky removes depth cues (no aerial perspective).
  - The critics read the walls as "corridor" or "bookends" and the fins as "planks".
  - The architecture is sophisticated in its geometry, not yet in its appearance.
- **Not solvable here without look-dev:**
  - aerial perspective or fog for depth layering;
  - tread/riser value contrast so the stairs read as stairs (A3 critic's test);
  - light raking across the lip so it reads as a ledge, not a matte.

  These were not attempted because of your instruction against materials and effects at this stage.
- **Solvable in geometry next:**
  - human-scale cues: step height ≈ 0.17 m in the near field, a balustrade or a doorway module;
  - a sculpted lip: a chamfer or projecting nosing, and visible return ends at the stair's sides;
  - an opening that travels past the letter bodies' undersides rather than along plain faces;
  - removing the A2 foreground whip by starting the climb closer to the stair.

## §11-8 Recommendation (not a selection)
This is for you to decide. If one direction is developed, I would recommend the **A3 recognition mechanism** (rising over
the top step of the chamber stair):
- it gives the cleanest measured result: no letter before f267 and a 0.50 s whole-word event;
- it has the calmest motion: 15°/s maximum turn rate and 1.65 H/s maximum speed.

I would combine it with **A2's opening idea**: architecture made from the letter bodies themselves, seen from below, which
critics found the most layered opening. This means combining the concepts on a newly designed path, not the coordinates,
per your instruction.

A1 is not recommended as the recognition mechanism: letters are readable early and it produces a false word. Its
foundation method (the integrated ground) is recommended for all.

## §11-9 Remaining risks and creative limitations
1. **The final frame is frontal and flat by construction.** Monument feel must come from context, lens and look-dev. This
   is a real limit of perfect forced perspective (OBSERVED by all critics).
2. **The world is not yet immense in clay.** There are no human-scale cues, and long plain stretches occur in A2v2
   (global f252–271) and A3v2 (f223–263).
3. **The lip may read as a matte or wipe** until it has form and light.
4. **A2v2 foreground whip:** 152 %W/s pixel pan at global f217–222 (MEASURED).
5. **Pan speeds exceed the 14.3 %W/s guide in all three** (27–152 %W/s, WARN). All three paths also start already moving
   at speed (OBSERVED), which is intended if a previous shot precedes this one.
6. **The hold is short in A2v2 (0.5 s).** A longer hold needs an earlier reveal or a longer shot.
7. **The post-reveal transition to the portal** needs a scale change that a natural lens move cannot fully supply
   (23 mm needed).
8. **Blind recognition is untested.** The proxies and the non-blind critics cannot replace the human test.
9. **The convergence target is still the C2 upright wordmark proposal**, pending your D-P3-2. Proof 04 proposes no
   further wordmark geometry change.

## Blind-review kit (`review/blind_kit/`)
- Viewer files:
  - three neutral sequences, `P4_sequence_N.mp4`, `P4_sequence_R.mp4` and `P4_sequence_W.mp4`: 1 s black, then the clay
    picture with a frame/time counter, no title or word;
  - `README_FOR_VIEWERS.md`, which does not mention the word.
- Host files, kept separately: `HOST_INSTRUCTIONS.md` (one sequence per viewer) and `KEY_DO_NOT_SEND.json`.

## Other deliverables
- **Keyframe sheets:** `review/keyframes/KEYFRAMES_A{1,2,3}v2.png`. Every 6th frame, with the beats: mystery 144–199,
  relationship 200–249, reveal 250–279, hold 280–311.
- **Geometry and depth diagrams:** `review/diagrams/GEOMETRY_W4v2_A1_A2.png` and `GEOMETRY_W5v2_A3.png` (plan and
  elevation, letters with k, sight lines, paths with 1 s dots, dimensions table), plus `REVEAL_GEOMETRY.png`.
- **Path comparison:** `review/diagrams/PATH_COMPARISON.png`. It plots distance to C, height, speed, turn rate,
  alignment error, word visibility, readable letters and partial-word run.
- **Recognition timing:** `review/diagrams/RECOGNITION_TIMING.png`.
- **Critics, verbatim:** `review/critics/v1_A1_A2_A3_critics.md` and `v2_A1_A2_A3_critics.md`. The v2 file includes my
  verification table.
- **QC:**
  - Recorded in `gates.json`, blocking stage: PASS on silhouette ×2, media ×3 and video_motion ×3, with the pan-speed and
    kick WARNs listed above.
  - Critic notes recorded as evidence.
- **Review packs:** `review/packs/A*v2/`, containing review.mp4, compare.mp4, strips, onion, motion, CRITIC_BRIEF.
- **Render cost:** all Proof 04 Workbench jobs, including scouts and tests, total 256.8 s over 51 jobs (MEASURED). The
  delivered v2 set took 64.8 s for clay and 36.8 s for ID.

## A verified fix worth knowing
In v1 the ascent stair's top step was level with the sight plane at its back edge, so its front edge stood 0.0789 × tread
above the plane. From C it trimmed about 1.8 px of every letter foot at 960x540:
- before the fix: SIL boundary p95 2.0 px, FAIL;
- after keeping the top step's front edge under the plane: IoU 0.9877 → 0.9961, p95 0 px, PASS (VERIFIED by re-render).

## Decisions requested (only in your own words)
- **D-P4-1.** Which direction, if any, goes forward? (None is approved. Recommendation above: A3's mechanism with A2's
  opening idea.)
- **D-P4-2.** Is the physical lip reveal the recognition mechanism to develop: a horizontal edge, all letters at once,
  0.33–0.50 s measured?
- **D-P4-3.** Is foundation method A (one ground on the plane through the viewpoint) accepted as the default, and B and C
  set aside?
- **D-P4-4.** Post-reveal: hold, a push-in within a tolerance you set (proposed E ≤ 1 % cap → ±3.5 m), or a lens breathe
  about C (error 0)? Which, and how much?
- **D-P4-5.** Transition into OFFICIAL, the red TV and the portal: a modest lens breathe plus a designed transition in the
  next sequence, rather than a 23 mm zoom?
- **D-P4-6.** Are the chamber walls and flank masses (proportioned in letter-stem modules) acceptably "connected to the
  letter construction", or too generic?
- **D-P4-7.** Run the human blind test with the kit, and how many viewers per sequence?
- **D-P4-8.** The C2 upright wordmark (D-P3-2) is still pending.
- **D-P4-9.** Next round: still Workbench geometry-only? Or may limited look-dev tests (value contrast, aerial
  perspective, raking light on the lip) be done, as the clay proofs suggest?
