# MICAF ident 01: Direction A "Light in the cut", blocking v06 (the strands emanate from the M)

**Status (1 Dec 2026): nothing is approved.**
- **The Director's words.** To "Build v06 with V20 (darker window) first?" the answer was **"Yes, build v06"**, then
  **"let the strands emanate from the M"**.
- **Not an approval.** Both are go-aheads to revise, not approvals of any stage. `gates.json` holds QC and critic
  notes only.
- **How I read them (INTERPRETATION; `V06_DESIGN.md`).**
  - v06 includes V20 first, plus V21, V14, V15, V16 and V17 from the v05 report.
  - V22 is the new direction: every strand leaves the M's own face.
  - V18 is superseded by V22, and V19 is folded into it (a deeper gold).
  - Correct me if you meant less.
- **Unchanged, because they are still your decisions:** D-27 (the strand act's length; 15 s kept), D-28 (beat 7
  not built), D-25, D-23, D-16, D-17, D-20 and D-22.
- **What this is.** A 320×180 blocking proof, with flat brand colours and no bevels.
- **Where it stands.**
  - Every v06 proving check passes, except GLINT-SPILL (195 px against 406 in v05; the rule is 30).
  - Plan checks: 46 of 52 pass (v05: 35 of 45).
  - One check newly fails: CUT-LEAD, on 2 frames where V16's rim fade meets the strands.
  - **The critics.** Neither says the window is not dark any more. Critic 1 finds that "a mark that gives off its own
    light" reads well at f114–132. Both critics' main problem is new: the motion stops for about a frame at the
    pass-through (f146). That is CONFIRMED (frame difference 1.4), with its cause measured (§5). V23 is proposed (§7).

## Watch first
- `review/review.mp4`: normal speed, 24 fps, 15 s.
- `review/review_x3_view.mp4`: the same at 960 px wide, for a small screen.
- `review/compare.mp4`: v05 | v06 side by side.
- `sheets/emanation_keys.png`: the strands leaving the M, f104–147. `sheets/v05_same_frames.png` shows v05 at the
  same frames.
- `sheets/v06_keys.png`: 32 key frames of the whole film.

## 2. What v06 changes (`V06_DESIGN.md`)
- **V22, the strands emanate from the M.**
  - The first strand leaves T1 in gold at f104.
  - Then groups of strands leave the faces outward from the cut, f108–132. Each strand is in the face's colour
    where it starts: red on the left, orange on the right. Each runs toward the camera.
  - The bundle's vanishing point stays on the cut's centroid, so the strands stay fixed to the mark as the camera
    pushes.
  - As the camera reaches the cut, the faces clear and fade, f137–146. The M dissolves into its own strands, and the
    camera passes into the burst.
  - A quarter turn of the bundle about its axis, f148–168, makes the strands that left the face below the cut into
    the wall, sorted by face colour.
- **V20:** rims at 1.0 (were 4.0), so the open cut is a dark window.
- **V21:** the last strand is a thin, edge-to-edge strip, the same width as the wall's strands.
- **V14:** the exit spark at 3× radius.
- **V15:** the glint's peak at 6 (was 10), chosen by a test (`diag/glint_test/RESULT.md`).
- **V16:** the faces and rims fade over f141–146, so the crossing no longer drops in one frame.
- **V17:** camera B lands at f247 (was f250).

## 3. Measured (all MEASURED; recorded in `gates.json` with `gate.py record-qc`)

### 3.1 The v06 proving checks, v05 → v06 (the same check run on both)
| | Check | v05 | v06 | Rule |
|---|---|---|---|---|
| V20 | PLAN-WINDOW-DARK: dark share inside the cut, f108–135 | 0.00 | **0.74** (0.65 → 0.84) ✔ | ≥ 0.4 |
| V22 | PLAN-EMANATE-OUT: lit share outside the M's silhouette, f118–135 | 0.0003 | **0.131** (0.02 at f118 → 0.23 at f130) ✔ | ≥ 0.005 |
| V22 | PLAN-EMANATE-ROOT: share of that light in shapes touching the M | 1.0 (1 frame) | **1.0** on every frame ✔ | ≥ 0.9 |
| V22 | PLAN-EMANATE-HUE: hue left of the VP minus right | +0.6° | **−28.6°** (red left, orange right) ✔ | ≤ −5° |
| V21 | PLAN-LAST-THIN: last strand's width / the wall's | 2.54 (7.75–8.25 px) | **1.0** (3.25–3.75 px against 3.75) ✔ | ≤ 1.5 |
| V21 | PLAN-LAST-EDGE: borders the last strand touches | 1 | **2** ✔ | ≥ 2 |
| V19 | PLAN-GOLD-SAT: gold saturation f150–158 | 0.488 | **0.678** ✔ | ≥ 0.6 |
| V16 | PLAN-ENTRY-STEP: largest one-frame luma step f110–160 | 16.6 (drop at f146) | **7.8** (rise f128 → 129, as the strands grow) ✔ | ≤ 8 |
| V17 | PLAN-KEY-CAM: camera B progress when the keystone starts | 0.955 | **0.98** ✔ | ≥ 0.97 |
| V14 | PLAN-EXIT-SPARK: frames with the last spark ≥ 6 px at ≥ 200 | 0 | **3** (22 px each, f350–352) ✔ | ≥ 2 |
| V15 | PLAN-GLINT-SPILL: px changed outside the block | 406 | **195** ✘ | ≤ 30 |
| V15 | PLAN-GLINT-SEEN: frames with the glint seen | 25 | **24** ✔ | ≥ 12 |

The v06 checks were written before the full render, and each was run on v05 first. Each fails on v05 where v05 had
the problem it was written for (`v05/qc/plan_qc_v06checks.md`). **ENTRY-STEP passes with 0.2 to spare.** Its
largest step is now inside the emanation (f128 → 129), not at the crossing.

### 3.2 The strand act (v05's checks against NF_01, unchanged)
| Check | v05 | v06 | Rule |
|---|---|---|---|
| PLAN-STRAND-VP: frames with the measured VP inside the picture, from f146 | 15 | **18** (0.75 s; NF_01 1.12 s); measured vs planned VP median 0.8 px, max 19.8 px | ≥ 10 |
| PLAN-STRAND-TURN: rms angle vs the plan's roll | 0.63° | **0.60°** | ≤ 3° |
| PLAN-STRAND-ORDER: colour sorted across the wall | 0.894 | **0.911** (NF_01 0.67–0.84) | ≥ 0.6 |
| PLAN-STRAND-CONT: strands run edge to edge | 1.0 | **1.0** | ≥ 0.85 |
| PLAN-STRAND-WHITE: near-white share of lit px, f104–198 | 0.009 | **0.000** | ≤ 0.03 |

### 3.3 The other plan checks: 46 of 52 pass
**Better than v05:**
- SPECTRUM-COVER 0.422 → 0.628 (passes);
- CUT-GREY-A 9 → 0 frames (passes).

**Changed, and still passing:**
- **White share 0.032 → 0.051.** The worst frame is f147, the burst's centre.
- **JOIN-MATCH 0.971 → 0.792.** The strand is now 2 px instead of 8, so a 1 px offset weighs more in the overlap.
- **JOIN-LUMA 0.13 → 2.5.**
- **CAMB-START 0.178 → 0.196.**

**Failing:**
- **CUT-LEAD 2 (== 0). NEW in v06.**
  - At f144 and f145, the band along the cut's edges is no longer brighter than the 95th percentile outside the cut
    (edge median 180 and 116, against 206 and 209).
  - This is V16's design: the rims fade with the faces, and their strength is 0.35 at f144 and 0.10 at f145 (plan
    keys). At the same time, the strands outside are at full strength: about half of the brightest px are saturated
    strand px.
  - The rule was written for V1-a (the rim leads the entry). Whether it should stop at f143 is a QC question for you
    (D-16).
- **WINDOW-TEXTURE 0.65 (≥ 2.0).** It fails by V20's design: the window is now dark, not textured (V06_DESIGN.md
  said it would). I propose retiring it in favour of WINDOW-DARK (D-16).
- **GLINT-SPILL 195 (≤ 30).** It halved. The rest is the compositor's glare (v05, VERIFIED).
- **BAR-ONEBYONE 63, EXIT-ONE 2, FACE-SAT 3.** The same causes as in v05: a fast gather by design, a 1 px fragment
  at f344, and the white cut counted at f44–46 (D-16).

### 3.4 Other QC
| | v05 | v06 |
|---|---|---|
| Camera A / cut / beams | PASS / PASS / PASS | PASS / PASS / PASS |
| Camera B | ease-start FAIL 0.30 (V5's moving start; D-16) | the same, 0.30 |
| Video motion | PASS; warns pan speed 457 %W/s, kick f166–167 | PASS; warns pan speed 483 %W/s (the burst and roll), kick f168 (INFERRED: the end of the yaw turn and of the spin, both at f168) |
| Media, beat windows | FAIL: black 14.04–14.96 s (exit hairline frames); freeze 11.38–11.88 s | FAIL: the same two, plus **black 8.08–8.25 s**. Those are f195–198, the lone strand: it now lights 1.2 % of the frame (v05: 2.2 %), so the black detector counts those frames as black. **This is new and a side effect of V21** |
| Flash proxy (not certified) | peak 0.19 at f184; at most 3 transitions in any second | peak **0.27 at f148** (the burst); at most **2** transitions in any second |
| Render cost (Cycles CPU, 320×180) | strand frames 3.8 s/f (max 6.1) | f1–103 0.71 s/f; strand frames f104–198 **4.4 s/f (max 8.8)**; shot B 0.36 s/f. 506 s of rendering, 8 min 38 s wall |

**The picture is brighter in the second half of shot A.** Mean luma f130–145 is 70–93 (v05: 36–69), and the
burst peaks at 99 at f148 (v05: 39–45). NF_01's wall measured 37.5–85 in the v05 study.

## 4. What I saw (OBSERVED on the sheets)
- **The cut is a dark window** (f104–135), with thin white edges. There is a dark round shape in it at f104, where the
  iris clears.
- **The strands come out of the M** (f108–140).
  - The gold strand leaves the bottom of the V first (f108–114).
  - Then red strands spread from the left faces and orange strands from the right, like wings. They run outward and
    toward the camera, over the faces.
  - A heavier red fan points down-left, from the band below the cut that becomes the wall.
  - The lower right has fewer strands.
- **The M dissolves** (f141–145). The faces fade. At f143 the two rims are left as long white diagonals across the
  frame, near the lens, before they go out at f146.
- **The burst, the parallel turn, the wall, the gather** (f146–194) read as in v05. The colour now runs from red to
  orange across the wall, with no pale gold.
- **The last strand** (f195–198) is one thin gold line from the top edge to the bottom. At f199 the cut lands on it,
  and it widens into the Bridge over f199–205.
- **The end spark** (f350–352) is now a visible glowing dot.

## 5. Critic notes, checked against measurements
Two zero-context critics read only `review/CRITIC_BRIEF.md` and the strips (`review/critic_1.md`, `critic_2.md`;
recorded with `gate.py record-critic` as notes, not a gate). I then measured each claim on the delivered frames or
the saved tracks. Their notes are evidence; they approve nothing.

**v05's main problem is gone.** Neither critic says the window is not dark. Critic 1 sees it dark from about f105, and
WINDOW-DARK measures 0.65–0.84 over f108–135. Critic 1 also writes that "a mark that gives off its own light" reads
well at f114–132.

**Both critics' main problem: the motion stops at the pass-through (f145–147).**
- **CONFIRMED by measurement.** The mean frame difference is 6.0 at f145 and **1.4 at f146**. Around it, it is 13–24
  (f138–144) and 17–59 (f147–152). One frame is almost a repeat, at the film's fastest moment.
- **Cause (MEASURED from the camera track and geometry; not yet re-rendered as a test).**
  - Camera A moves 0.138 m a frame straight along the push axis, with 0.000° of rotation, through f151.
  - The strands are long lines along that same axis. Moving along them does not change them on screen.
  - The bundle's turn (the vanishing point's move) starts at f147. I held it exactly until f146 so the roots would not
    slide on the face (the Catmull-Rom fix).
  - The faces and rims, the only other things changing, are gone by f146.
  - So for about a frame nothing on screen moves.
  - Critic 1's "the push eases out to zero" is **CONTRADICTED**: the camera's speed is constant there.
- **The same mechanism makes the whole tunnel read only through the bundle's turn.** Forward speed is invisible inside
  long parallel strands (V23, §7).

**Other claims, checked:**
| Claim | Critic | Verdict | Measurement |
|---|---|---|---|
| The faces vanish in about one frame (f141→142) | 2 (1: "not confirmed see-through") | **PARTLY CONFIRMED** | The fade is keyed over f141–146 (level 0.8, 0.72, 0.52, 0.28, 0.08, 0), but most of the change falls on f142–143 (frame difference 23–24 against 13–16 before) |
| The meeting point sits at bottom centre and climbs, then reverses | 2 | **CONTRADICTED** ~~It never climbs.~~ **ERRATUM (2 Dec 2026): PARTLY CONFIRMED.** The same least-squares measure run from f138 (v07 report §5) shows the point climbing over f142–146, y 89 → 72 (17 px), before it descends. "Bottom centre" and the size of the climb remain contradicted. **Note (2 Dec 2026, v08 design):** that 17 px is the all-edges fit, which includes the white rims and the faces' edges. For v07, a rims-dark re-render showed the strands themselves rise 2.9 px (v07 report §5, erratum); v06 was not re-tested | The measured vanishing point is at (159, 71–73) at f144–147, about 40 % down the frame. It drifts 8 px left and 7 px down over f146–152, then leaves at the right edge around f164 (y 145–150). Measured matches planned within 2 px to f160. My first check started at f144 and missed the climb over f142–146 |
| The meeting point hovers, then darts out | 1 | **CONFIRMED** | It moves 8 px over f146–152 and 14 px over f152–155, then about 270 px over f155–163 |
| The turn and the roll stop at horizontal (f166–171) | 1, 2 | **CONFIRMED** | Angular speed 6.5°/f at f166, then 1.9, 1.6, 1.5, 1.0, 0.8 (f167–171), then 5.2 at f172. From f172 the roll follows the plan within 1° (TURN rms 0.60°). It starts fast and slows, as intended. "The roll starts from rest" is **CONTRADICTED** |
| The strands relight at f193 | 2 | **CONTRADICTED** | The lit share falls on every frame in every half of the picture (left 0.214 → 0.145 → 0.091 → 0.057, f191–194) |
| The last strand jumps from 41° to 54° at f197 | 2 | **CONTRADICTED** | It is one shape at 55.8° on every frame f195–199 |
| Several lines become one in a single frame (f194→195) | 1 | **CONFIRMED** | Lit px 3448 → 680, shapes 19 → 1 |
| The f195 line may not be one of the f194 strands | 1 | **CONTRADICTED** | Only 75 of its px are new at f195; it was already lit at f194 |
| The lone strand is still for 5 frames (f195–199) | 1, 2 | **CONFIRMED** | Frame difference 0.5–0.6, centroid moves 0.4 px/f. By construction, the strand is shot B's first frame scaled about each camera, so it holds its screen position until the cut. V21 made it thin and edge to edge, but it does not move |
| No visible cut in f193–200 | 1 | **CONFIRMED, as designed** | The cut (f198 → f199) lands on the same strand (JOIN-MATCH 0.79). That is the hidden join of D-17 |
| Act 1's mark is darker than the lock-up | 2 | **CONFIRMED, as designed** | Same hue and saturation (red 359–360°, 0.84; orange 24°, 0.76), value 0.73–0.80 against 0.90–0.99. Shot A's faces are at level 0.8 (V8-a, since v05). Critic 2's link to FACE-SAT is **CONTRADICTED**: FACE-SAT fails on f44–46 only, where the white cut is counted |
| The seal flashes a halo (f248–251) | 1, 2 | **CONFIRMED** | 496–1048 px outside the mark above luma 20 on f248–251, none by f252. Present since v04 (V3). Critic 2's link to the pan-kick warning is **CONTRADICTED**: v06's kick is at f168 |
| The hairline grows before it runs back (f344 → f345) | 2 | **CONFIRMED** | The bright shape's length is 42 px at f344 and 59 px at f345: the hairline exit starts at full length while the V is still closing |
| A greenish tint at f346–347 | 1, 2 | **CONFIRMED** | Bright px RGB (158, 166, 147), glow (28, 35, 25). This is the same tint as in v05, and its cause is still unknown |
| The end spark does not flare; the hairline glows more | 1 | **CONFIRMED in part** | EXIT-SPARK passes (22 px ≥ 200 on f350–352), but the glow above luma 20 is 1081 px at f346 against 564 at f350 |
| The cut tears open in about 2 frames, and the lower cut starts in the same frame (f25–27) | 1, 2 | **Unchanged since v04** (D-20, the tear). Their link to CUT-LEAD is **CONTRADICTED**: CUT-LEAD's frames are f144–145 |
| A pink tint for one frame at f19 | 1, 2 | **CONFIRMED, small** | Lit px are slightly redder at f19 (R−G +14, against +4 to +8 on f16–22). Not magenta |
| The white flares before it clears (f97–103) | 2 (1 saw the glow) | **CONFIRMED** | Px > 200: 834 → 939 (f95 → f102), glow above the block 17 → 64 px. It clears over f103–105 (939 → 451), the ease-out of the iris (f101–107) while the rims ramp up (f100–106) |
| The push is nearly still, then rushes (f75–142) | 1 | **CONFIRMED, as planned** | The block grows 81 → 95 px over f70–100. The planned speed is 0.3–0.52 m/s to f103, then 1.0 (f113), 2.5 (f124) and 3.4 (f139). This is D-23's timing, unchanged since v03 |
| The beats are crammed into about 2 s (f97–145) | 1 | **OBSERVED, agree** | This is D-27: the act is 0.42× NF_01's length |
| The build is a spray of dashes, and edges are ragged (f210–236) | 1, 2 | **Unchanged since v04** (the beams); not measured this round. Their link to BAR-ONEBYONE is **CONTRADICTED**: that check measures the strands at f189–198 |
| The strands read as wings, not rays toward the lens; the lower right is bare until about f125 | 1, 2 | **OBSERVED, agree** on the sheet (`sheets/emanation_keys.png`). Depth needs normal speed. The early groups' roots favour the upper faces (INFERRED from the group order, not measured) |
| The gold strand runs near and parallel to the lower slash (f109–113), so it may read as a second slash | 1 | **OBSERVED, agree.** The angle was not measured (too few gold px at 320) |
| The glint is not readable | 1, 2 | **At strip size, yes.** GLINT-SEEN measures 24 frames with ≥ 60 px changed at 320. Peak 6 is fainter than v05's 10 |
| The type dims as a block on exit | 1, 2 | **Not checked this round** |

**What the critics could not judge from stills:** whether the strands read as coming toward the camera, strobing in
the unblurred strand fields (a motion-stage question, with blur), and the exit's pace.

## 6. Causes found in this round
- **The +11.7 jump in the key-frame proofs was VERIFIED: opaque fading faces.** Faded by emission alone, the faces
  stayed opaque and hid the lines behind them, which then appeared all at once. The fix was to let the faces clear
  ahead of their fade. VERIFIED by proofs 4–5: +9.8, then +7.2.
- **Wedge-shaped strands near the lens were VERIFIED: a constant width in metres.** Proof 1 showed them; the fix is
  cone strands.
- **VERIFIED: a held rotation interpolated with Catmull-Rom moved the vanishing point by 1.7 px at f120.** The fix
  holds it exactly.
- **The stop at the pass-through (f146): cause MEASURED, not yet tested by a re-render.** Camera A moves along the
  strands' axis without rotating, and the bundle's turn waits until f147 (§5).
- **CUT-LEAD's two frames: rim strength from the plan keys, bright px measured.** See §3.3.
- **The black-detect at f195–198: measured lit share.** See §3.4.

## 7. Proposals for v07 (only if you ask for them)
| | Problem (§5) | Proposal | Proving check |
|---|---|---|---|
| **V23 (first)** | The motion stops at the pass-through (frame difference 1.4 at f146). Forward travel is invisible inside long strands along the travel axis | (a) Start the bundle's turn at f143 with a monotone ease that overlaps the dissolve, instead of holding until f146. A monotone curve has no Catmull-Rom overshoot, so the roots do not slide. (b) Give each strand a faint travelling brightness pulse that runs toward the lens at the camera's speed, so forward motion reads in the tunnel | a new **PLAN-FLOW**: mean frame difference f138–165 ≥ 5 on every frame (v06: 1.4 at f146) |
| V24 | The turn and the roll stop at horizontal (0.8–1.6°/f over f167–171) | Overlap them: start the roll at f167 while the turn eases out, so the angular speed never dips below half its peaks | **PLAN-ROLL-CONT**: smallest angular speed between the turn's peak and the roll's ≥ 50 % of the smaller peak (v06: 0.8 / 5.2 = 15 %) |
| V25 | The gather ends with a one-frame drop to one strand, and the lone strand is still for 4 frames | Stagger the last 8 strands' fades one a frame (f190–197), and let the last strand slide 3–4 px into its join position over f194–198 (ease-in), so it is still moving when the cut lands | lit share drop ≤ 50 % a frame over f190–198, and frame difference ≥ 1 on f195–198 |
| V26 | The hairline exit starts at full length while the V is still closing (42 → 59 px), with a green tint | Start the hairline's return at the closing V's length, and render one frame with glare off to find the tint's source | the bright shape's length never grows over f338–352; the hue of f346 |
| V27 | The seal's halo (f248–251, up to 1048 px outside the mark) | A glare mask on the seal frames, or a lower seal strength | lit px outside the mark f246–254 ≤ 100 |

**Not proposed, because they are still your decisions:** a slower opening tear (D-20), the first act's push timing
(D-23), more time for the strands (D-27), shot A's face level (V8-a's 0.8 against the lock-up's 1.0). The beams'
spray look (f210–236) needs its own look at the build. I propose to measure it before changing it.

## 8. Decisions for you
- **D-30: revise into v07 with V23–V27, and which of them?** My recommendation is V23 first: both critics named the
  stop at the pass-through as the main problem, and the measurement confirms it.
- **D-27 now matters more.** Critic 1 found the act's beats crammed into about 2 s (f97–145). The emanation, the dark
  window and the gold strand each have about 8–12 frames. The options are the same as before:
  - a longer runtime (D-25);
  - a shorter first act (D-23);
  - keep 15 s.
- **D-16 now also covers:**
  - CUT-LEAD on the fade frames (f144–145, by V16's design);
  - retiring WINDOW-TEXTURE in favour of WINDOW-DARK;
  - MEDIA-BLACK on the thin lone strand (f195–198, lit share 1.2 %).
- **Shot A's face level.** Is 0.8 against the lock-up's 1.0 the right look (critic 2: "it is the same mark, but it
  is not the same colour")? This is a look decision.
- **Still open:** D-28, D-25, D-23, D-17, D-20, D-22, D-1, D-4, D-5, D-6, D-8, D-11.
- **D-12: toggleops.** It is still not connected in this session.
- **Not started:** the motion stage (480×270, blur) and any paid generation. Each needs your words.

## 9. Lessons added (`lessons/entries/`)
- `2026-12-01-strands-that-run-toward-the-lens-need-cone-geometry-to-keep-.md` (VERIFIED)
- `2026-12-01-a-face-faded-by-emission-alone-stays-opaque-and-hides-what-i.md` (VERIFIED)
- `2026-12-01-catmull-rom-between-two-equal-rotation-keys-still-moves-hold.md` (VERIFIED)
- `2026-12-01-travel-along-long-lines-parallel-to-the-camera-s-path-is-inv.md` (cause suspected: measured, not yet
  reproduced)
