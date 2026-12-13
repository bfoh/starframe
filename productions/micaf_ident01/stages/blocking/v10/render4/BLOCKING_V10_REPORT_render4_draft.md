# MICAF ident 01: Direction A "Light in the cut", blocking v10 (V36, the comb)

**Status (3 Dec 2026): nothing is approved.** This is v10's fourth render. Renders 1–3 are kept in `render1/`,
`render2/` and `render3/`. Each render was measured. Two zero-context critics read render 2, and two new ones read
render 4.
- **Your words.** With v09's frame f103 attached:
  **"let's do one more round of iteration before the sound . at this point of the video where the strands are about to
  burst forth, this is how i want it. i want the 'M" or this image attached to seamlessly transition into the strands
  of evenly spaced vertical or diagonal strands of colored lights wihch also seamlessly transitions into the next
  frames. let the transitions be smooth, seamless and beautiful to the eye of the viewer. you are at liberty to make
  one more reference to our reference. you the toggleops mcp and all skills and superpowers you may need to come up
  with a more elegant and professionally delivered animated ident. consider this to be our last iteration if the
  outcome is clean and professional comparable to the hollywood standard that we envision."**
- **Not an approval.** I took this as a go-ahead to revise. It approves no stage. It does not start sound, the motion
  stage (480×270, blur) or a final render. `gates.json` holds QC and critic notes only.
- **"The last iteration if the outcome is clean and professional."** Whether it is clean and professional, and
  whether it meets the standard you envision, is your judgement. I do not call it Hollywood, approved or final.
  - This is a 320×180 blocking proof with flat brand colours and no bevels.
  - Finish, motion blur and sound cannot be judged from it yet.

## Where it stands (MEASURED unless marked)
- **f1–103 are v09's.**
  - Your f103 matches v09's within 4 code values (3 px above 2).
  - f1–102 and shot B (f199–360) match within 2.
- **The M becomes its strands with no visible swap.** At f104 the M is redrawn by the strands' shader on a copy of its
  own solid. That frame differs from f104 rendered with the M kept by at most 1 code value, with 0 px above 2
  (PLAN-COMB-SWAP).
- **All 11 v10 checks pass.** They were written before the first render and run on v09 first; v09 fails 8 of the 10
  that can run on it.
  - Strands at one angle: 0.007° from 54.97°.
  - Evenly spaced: coefficient of variation 0.034.
  - 100 % of lit px on a planned strand.
  - The gold strand is the same line from f110 to the cut: 100 % of gold px on it.
  - The gather goes outside-in, and both sides empty in step on screen (amended rule, §2.1).
  - The line matches across the cut: 0.12 px / ° (PLAN-CUT-MATCH), core colour within 7 (PLAN-CUT-LOOK).
  - Red not clipped: 0.2 % of lit px at most.
  - The camera never speeds up again after its peak.
- **Plan checks: 46 of 49 pass.**
  - PLAN-SPECTRUM-COVER (0.264) fails by design: thin spaced strands light a quarter of the frame. That is D-16.
  - PLAN-FACE-SAT and PLAN-GLINT-SPILL fail as in v09, in unchanged frames.
- **The transformation no longer stops and starts.** This was both render-2 critics' first problem (§3, §5).
  - The mean change a frame inside the mark's box now runs 5.2, 5.4, 3.8, 3.1, 4.6, 5.8, 3.9 over f104–110, then
    5.3–8.8 through f118.
  - Render 2 had a jump (8.7 at f104), a lull (2.0–2.6 at f106–107) and a stall (5.0, 4.5 at f117–118).
  - The cut's glow fades over f104–107 (render 2: f104–105).
- **Pace against v09.** The strand act changes 6.5 code values a frame on average, peaking at 14.8 (f131). v09's
  burst and turn averaged 22.5 and peaked at 58.2.
- **Two new zero-context critics read render 4.** §5. Their notes are evidence, not approval.

## How I read it (INTERPRETATION; `V10_DESIGN.md`)
- **"This is how i want it"**: f1–103 stay exactly as v09, and shot B (f199–360) is not rebuilt.
- **The M turns into the strands itself.** Nothing is laid over it and there is no cut away from it.
  - From f104 the strands' own shader draws the M on a copy of its solid, invisibly.
  - Then, from the gold strand outward, its faces narrow into evenly spaced strands of their own colours.
  - The strands grow past its outline into a wall.
- **Diagonal, not vertical.** The strands run at the M's own keystone angle, 54.97° on screen. That is the angle of the
  Bridge's slashes and of the lone strand that shot B opens on, so the strands need no turn or roll to reach the next
  shot. Vertical would need a 35° roll before the cut. If you want vertical, it is one plan value plus a roll (D-39).
- **"Which also seamlessly transitions into the next frames"**: the wall gathers to the gold strand, and that strand
  is shot B's first line across the cut.
  - This overlaps V32 ("the gold strand to the cut"), which you answered "Not now" on 2 Dec.
  - I built it because this request asks for the strands to lead into the next frames (D-40).
- **Dropped:** v09's radial burst, the tunnel, the vanishing point's crossing, the turn and the roll. D-35–D-38 were
  about those elements, so they do not apply to v10. They stay yours to close for v09.

## Things I must say plainly
- **No "toggleops" tool exists in this session** (as at v05, D-12). I could not use it.
- **"All skills and superpowers" does not authorise paid generation.** Nothing was generated with Kling, Seedance,
  Higgsfield or any other paid service. Every pixel is Blender, built by script, Cycles CPU, headless, under
  `nice -n 19`.
- **The reference.** I re-read NF_01's verified principles and used its grammar only, never its images or its mark:
  - one line becomes many;
  - long, thin strands, edge to edge;
  - colour sorted across the bundle;
  - the movement is the camera;
  - the wall narrows to the mark.

  The private study media were not opened and are in no deliverable.

## Watch first
- `review/review.mp4`: normal speed, 24 fps, 15 s.
- `review/review_x3_view.mp4`: the same at 960 px wide, for a small screen.
- `review/compare.mp4`: v09 | v10 side by side.
- **Sheets (`sheets/`):**
  - `transition_v09_v10.png`: the moment you pointed at, f100–124; rows v09, render 2, render 4;
  - `unfold_v10.png`: the striped M and the unfold, f108–134, every frame;
  - `gather_cut_v09_v10.png`: the gather and the cut, f176–206; rows v09, render 2, render 4;
  - `rims_render1_render4.png`: the cut's rims, f106–114; render 1 (grey) above render 4;
  - `v10_keys.png`: 18 key frames, f96–199.
- `V10_DESIGN.md` covers the design beat by beat, the proving checks and every proof.
- `diag/` holds every proof and test named here.

## 1. What v10 does (V36, `V10_DESIGN.md`)
| Frames (s) | What happens |
|---|---|
| f1–103 (0–4.25 s) | v09, unchanged |
| f103–111 | **The cut clears from its centre outward**, its glow fading with it |
| f104 (4.29 s) | **The swap.** The M is now drawn by the strands' shader on a copy of its own solid, with its own surface |
| f104–110 | **One line first.** The gold strand narrows out of the M's face along the Bridge's centre line and runs out to the frame's edges |
| f107–115 | The cut's rims take on the M's red and orange (f107–110), then fade (f109–115) |
| f110–117 | **The striped M.** From the gold strand outward, band by band, the M's faces narrow into evenly spaced strands; its cuts stay as gaps |
| f116–130 | **The unfold.** The strands grow along their length past the M's outline until they fill the frame |
| f130–176 | **The wall.** Even 55° strands, red on the left, orange on the right, gold between; the camera's push slows; faint pulses only dim the strands |
| f176–194 | **The gather.** The strands go out from both frame edges inward, both sides in step, faster at first |
| f188–198 | **The swell.** The lone gold strand brightens into the cut |
| f198 \| f199 | **The cut** to shot B's first frame, unchanged |

- **Camera A** keeps v09's path and speed to f103, then follows one quartic speed profile:
  - peak 0.720 m/s at f119;
  - a monotone fall to 0.144 m/s at f198.

  Its last distance (2.538 m) is solved so that the gold strand lands on shot B's line.
- **Rendering.**
  - The strand act, f104–198, renders at 64 samples without the denoiser (`COMB_CLEAN`). At 4 samples the denoiser
    pushed 1.5-px red strands to R 255 (VERIFIED, `diag/nodenoise`).
  - f1–103 and shot B keep the blocking preset.
  - Shot A took 260 s, shot B 61 s.

## 2. Measured (all MEASURED; recorded in `gates.json` with `gate.py record-qc`)

### 2.1 The v10 proving checks
| Check | v09 | Render 1 | Render 2 | Render 3 | **Render 4** | Rule |
|---|---|---|---|---|---|---|
| PLAN-COMB-SWAP: px of f104 more than 2 from f104 with the M kept | not run | 0 | 0 | 0 | **0** ✔ | ≤ 20 |
| PLAN-COMB-ANGLE: median strand angle − 54.97°, f130–176 (AMENDED) | 73.8 | 0.007 | 0.007 | 0.007 | **0.007** ✔ | ≤ 0.5 |
| PLAN-COMB-EVEN: coefficient of variation of the spacing | 1.03 | 0.034 | 0.034 | 0.034 | **0.034** ✔ | ≤ 0.08 |
| PLAN-COMB-ONLINE: share of lit px on a planned strand, f126–190 | 0.039 | 1.0 | 1.0 | 1.0 | **1.0** ✔ | ≥ 0.97 |
| PLAN-COMB-SEAM: lit px off every strand at the M's outline, f116–134 | 0.57 | 0 | 0 | 0.011 | **0** ✔ | ≤ 0.03 |
| PLAN-GOLD-TRACE: share of gold px on the gold strand, f110–198 (AMENDED) | 0 | 0.971 | 1.0 | 0.582 ✘ | **1.0** ✔ | ≥ 0.95 |
| PLAN-CUT-MATCH: the line's offset / angle across the cut | 0.13 | 0.12 | 0.12 | 0.12 | **0.12** ✔ | ≤ 0.5 |
| PLAN-CUT-LOOK: its core colour across the cut | 66 | 7 | 7 | 7 | **7** ✔ | ≤ 30 |
| PLAN-GATHER-ORDER: outside-in, both sides in step (AMENDED after render 2) | 13 | — | 1.74 ✘ | 0 | **0** ✔ | 0 |
| PLAN-COMB-CLIP: share of red px past the brand level | 0.388 | 0.001 | 0.001 | 0.014 | **0.002** ✔ | ≤ 0.02 |
| PLAN-CAM-FLOW: frames after camera A's peak where it speeds up | 0 | 0 | 0 | 0 | **0** ✔ | 0 |

**All limits are PROPOSALS.** Three checks were AMENDED after a run; each is VERIFIED with a test or a measurement and
is still to be closed by you (D-16).
- **COMB-ANGLE.** The structure tensor reads thin anti-aliased lines up to 1.5° off: synthetic lines at 54.97° read
  56.1° (`diag/angle_test.txt`). It now fits each strand's principal axis.
- **GOLD-TRACE.** The colour gate counted the cut's white rims as gold (`diag/gold_trace_test.txt`). It now needs a
  saturation of at least 0.3.
- **GATHER-ORDER.** It now compares the two sides as shares of their own reach to the frame's edge, because the
  frame reaches 199 px left and 165 px right of the gold strand (§3).
  - By that rule, render 2 reads 1.74 and fails.
  - Render 1 was not re-run.
  - The rule's detail had labelled the screen's sides the wrong way round (my error); this is corrected.

### 2.2 The transformation, frame by frame
Measured inside the mark's box (x 95–230, y 55–155) and in the halo region above it (y 50–70).
| Frame | 103 | 104 | 105 | 106 | 107 | 108 | 109 | 110 | 111 | 112 | 113 | 114 | 115 | 116 | 117 | 118 | 119 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Halo luma, render 2 | 86.6 | 62.3 | 38.9 | 36.3 | 36.9 | 37.8 | 35.3 | 33.2 | 30.4 | 26.0 | 22.2 | 20.7 | 20.4 | 18.8 | 16.5 | 16.9 | 26.5 |
| **Halo luma, render 4** | 86.6 | **80.2** | **58.1** | **44.9** | **40.1** | 39.2 | 36.5 | 33.8 | 31.3 | 27.1 | 23.7 | 22.1 | 20.4 | 19.7 | 26.9 | 30.2 | 34.3 |
| Mark-box change, render 2 | 2.9 | 8.7 | 5.2 | 2.0 | 2.6 | 4.7 | 5.6 | 3.4 | 5.6 | 6.7 | 8.3 | 8.7 | 7.5 | 6.4 | 5.0 | 4.5 | 7.7 |
| **Mark-box change, render 4** | 2.9 | **5.2** | 5.4 | **3.8** | **3.1** | 4.6 | 5.8 | 3.9 | 5.3 | 6.4 | 8.0 | 8.8 | 8.6 | 6.6 | **8.5** | **7.1** | 8.5 |

- **The gold strand.**
  - It shows as a separate line from f107–108.
  - It meets both frame edges from f110.
  - Its principal axis reads 54.96–54.97° on every frame from f109.
- **The striped M is darker than the solid M.** Mean luma in the box falls from 55.3 (f103) to 21.5 (f116), because
  1.5-px strands at a 6.5-px spacing cover about a quarter of the face (D-43).
- **The whole frame's change.**
  - f104–116: 1.3, 1.4, 1.0, 0.8, 1.2, 1.8, 1.5, 1.4, 1.6, 2.0, 2.2, 2.1, 1.7.
  - f117–131: it rises without a dip, from 2.6 to 14.8 (f131), as the wall fills the frame. It then eases to 4.2 at
    f186.
  - v09: 4.0 through f130, then 50–58 in the turn.

### 2.3 The wall, the gather and the cut
- **The gold strand drifts right 13.8 px over f110–198**, smoothly: at the bottom row it moves from x 105.1 to 118.9,
  at most 0.25 px a frame and slowing. This is the push's perspective: the camera moves toward the notch's centroid,
  not toward the gold strand.
- **The wall expands from the push's focus.** It grows 0.77 % a frame at f130, falling to 0.30 % at f172 (from the
  spacing). The outermost strands move up to about 1.5 px a frame across their length.
- **Colour across the wall (f150).** Along a line across the strands, the hue rises without a step: 358.7° (far
  left), 2.0° (−64 px), 9.8° (−9 px), gold 39.5°, 13.6° (+9 px), 20.3° (+55 px), 25.0° (+138 px).
  - The left half sits at 359–2°, the crimson deepening.
  - Vermilion (5–15°) lies within about 45 px of the gold strand.
  - Left strands are darker (R about 200, G 30–60) than right ones (R about 220, G 100–120). Both critics read this
    as two tones (D-41).
- **The gather, each side's farthest lit strand as a share of its reach to the frame's edge, left / right.**

  | | f180 | f182 | f184 | f186 | f188 | f190 |
  |---|---|---|---|---|---|---|
  | render 2 | 0.95 / 0.96 | 0.74 / 0.90 | 0.53 / 0.65 | 0.32 / 0.39 | 0.21 / 0.26 | 0.06 / 0.07 |
  | **render 4** | 0.95 / 0.95 | **0.74 / 0.71** | **0.53 / 0.52** | **0.32 / 0.33** | 0.21 / 0.20 | 0.06 / 0.07 |

  The gold strand is alone from f192.
- **The swell.** Within 6 px of the line, f188 → f198:
  - peak luma 230.5 → 252.7;
  - px above 200: 338 → 596;
  - mean luma 54.5 → 86.2.
- **The cut.** f198 → f199: offset 17.36 → 17.33 px, angle 54.95° → 54.83°, core 255/255/216 → 255/255/223.

### 2.4 The other QC
- **Camera A:** PASS.
- **Camera B:** CAM-EASE-ENDS-START fails, as in v09; shot B is unchanged.
- **Cut and beams' motion:** PASS.
- **Video motion:** PASS, with the same two warnings as v09 (VID-PAN-SPEED, VID-PAN-KICK at f203).
- **Media:** the same freeze window as v09 (11.375–11.92 s, the hold).
  - The same exit black (14.04–14.96 s).
  - One black window at 7.958–8.125 s: the lone thin strand on black. v09 had it at 8.125–8.25 s.
- **Flash proxy (not certified):** at most 2 transitions in any second; peak 0.123 at f204.
- **Plan checks.** v10 vs v09, the ones that changed:
  - JOIN-LUMA 2.5 → 0.36;
  - READABLE 56 → 72 frames (f73–144);
  - ENTRY-STEP 6.3 → 2.65;
  - JOIN-MATCH 0.79 → 0.88;
  - CUT-LEAD 8 → 0;
  - BAR-RED-SAT 0.81 → 0.86;
  - SPECTRUM-COVER 0.59 → 0.264 ✘ (D-16);
  - CUT-GREY-A 0 → 1 frame (f105, within its limit of 1).

## 3. Render 1 → 2 → 3 → 4 (MEASURED)
- **Render 1 → 2: the rims.** Looking at render 1's every-frame strip, the cut's white rims read as grey bars over the
  opening face at f111–113 (OBSERVED). White light at half strength over black is grey.
  - The rims now turn to the brand ramp of world x before they fade.
  - Near-neutral px in the mark fell from 63–378 to 0 on every frame f108–116 (`diag/p7`).
- **Render 2 → 3: the critics' rhythm and the gather.** Two critics read render 2 (`render2/review/critic_1.md`,
  `critic_2.md`). Their claims are checked in `render2/review/critic_checks.md`. Both ranked the transformation's
  stop-start rhythm first, and both saw the gather empty the upper left first. Both were CONFIRMED by measurement
  (§2.2, §2.3). Three changes:
  - **The cut's iris continues more slowly after f103** (cubic, monotone, to f111; f≤103 unchanged). The interior
    holds its strength until the iris is done.
  - **The unfold starts as the last bands narrow** (`COMB_OUT0` 0.58 → 0.40).
  - **The gather is scaled per side by its reach** (`COMB_GATHER_SIDE` 1.0 / 0.83).

  They were proved on every frame f100–128 and f176–194 (`diag/p8`).
- **Render 3 → 4: the rims' half-tint.** Render 3 failed PLAN-GOLD-TRACE at f110 (0.582).
  - OBSERVED at full size: rims half-way from white to orange were a pale peach beside the gold strand as it reached
    the frame's edges.
  - The rims now tint over f107–110 and fade over f109–115.
  - Proved on f104–118 (`diag/p9`). Render 4 reproduces p8 and p9 exactly.
  - Render 3 had no critics.
- **Other critic points, checked on render 2:**
  - **REFUTED:**
    - that the line's angle changes at f110–111 (54.96–54.97° on every frame);
    - that the last line may be a different strand (100 % of gold px on the gold strand, at most 0.3 px a frame);
    - that the line does not brighten into the cut (it does: §2.3; it is subtle at strip scale).
  - **CONFIRMED:**
    - the gold strand's 13.8-px drift, which is the push's perspective;
    - the darker striped M (D-43).
  - **PARTLY:**
    - the two-tone wall (D-41);
    - the sharpening at f104. Most of it was the glow, which is now spread; the render-setting switch adds 802 px
      changed by more than 10 (D-42).

__CRITICS__

## 6. Left as they are, for you (OBSERVED unless marked)
- **D-41, the wall's colour.** Its left half reads as one deep red and its right half as orange. The hue is continuous
  (MEASURED, §2.3), but vermilion lies only close to the gold strand.
- **D-43, the striped M's level.** The striped M is darker than the solid one (mean luma 55 → 22, MEASURED). Both
  render-2 critics noticed it.
- **D-42, the switch at f104.** The strand act renders without the denoiser from f104, so edges turn crisper there:
  802 px change by more than 10 code values (`diag/p6` vs `diag/p4`), alongside the glow's own change.
- **The wall's motion.** It expands from the push's focus, with the outermost strands moving up to about 1.5 px a
  frame. Whether that reads as crawl or shimmer at 320 px needs normal speed. Motion blur in the motion stage would
  change it.
- **Unchanged from v09, and raised again by the critics:**
  - the push before f103 reading as a hold;
  - the hairline's pink frame at f19 and its snap to the V at f25–27;
  - the jump from hairline to band at f199→f200;
  - the pull-back's start;
  - the beams' dashes;
  - the grey V at f249;
  - the glint's spill;
  - the 9-frame exit;
  - the spark's position.

  These are open decisions D-17, D-20, D-22, D-23, D-25, D-27, D-28, D-32 and D-33. None was changed without your
  words.

## 7. Lessons added this round (`lessons/entries/2026-12-03-*`; all with the cause verified)
- At 4 samples the denoiser overshoots thin emissive lines past their colour; measure clipping with it off first.
- Swapping a ray-aligned solid for a flat polygon is visible; swap in a copy of the solid with the same surface.
- macOS `seq -s,` leaves a trailing comma; build frame lists in Python.
- The structure tensor misreads thin anti-aliased lines by up to 1.5°; fit each strand's principal axis.
- A white additive rim faded over a dark gap reads grey; tint it to the surface's colour first.
- A glow fed by a clearing interior collapses faster than the clearing; measure the halo, not the key.
- A delay that separates two beats reads as a stall at 24 fps; overlap the next beat's start.
- "Both sides alike" is judged on screen; an off-centre axis needs each side timed to its own reach.

## 8. Open decisions (yours)
- **D-39 (new), diagonal or vertical.** The strands run at the keystone's 55°, so no roll is needed into shot B.
  Vertical is one plan value plus a 35° roll before the cut.
- **D-40 (new), the gold strand to the cut.** v10 carries it from f104 to shot B's first line. That overlaps V32,
  which you answered "Not now". Keep it, or end the gather on any strand?
- **D-41 (new), the wall's colour.** Keep it (crimson left, orange right, vermilion near the gold strand), or spread
  the vermilion wider: less crimson deepening, wider ramp (`COMB_CRIMSON`, `COMB_WIDE`). One render of shot A.
- **D-42 (new), the switch at f104.** Keep it, or render all of shot A at 64 samples without the denoiser (about
  +5 min). That would change f1–103 by render noise only, not design. Your f103 would then differ from v09's by
  noise.
- **D-43 (new), the striped M's level.** Keep it, or let the face's strands narrow more slowly (or brighten within
  the brand level) so the M dims less while it stripes. A blocking change of a few frames.
- **D-16 (open, extended).** The rules for:
  - SPECTRUM-COVER for the comb's thin strands;
  - the three amended v10 checks (COMB-ANGLE, GOLD-TRACE, GATHER-ORDER);
  - CUT-LEAD, WINDOW-TEXTURE and FACE-SAT, as before.
- **D-35–D-38** concern v09's burst and turn, which v10 does not use. They stay yours to close if you return to v09.
- **Unchanged and still open:** V32 ("Not now"; see D-40), D-32, D-33, D-25, D-27, D-28, D-23, D-20, D-17 and D-22.
- **Next stage.** You named sound as the next step. Sound, the motion stage (480×270, with blur) and a final render
  all wait for your own words.
