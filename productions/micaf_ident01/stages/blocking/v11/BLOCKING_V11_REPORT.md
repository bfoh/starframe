# MICAF ident 01: Direction A "Light in the cut", blocking v11 (V37, the roll)

**Status (3 Dec 2026): nothing is approved.** This is v11's second render, the one to watch. It is a 320×180 blocking
proof built from v10 render 5 and your answers to D-39 to D-45.
- Render 1 is kept whole in `render1/`. Two zero-context critics read it, and both of its changes in render 2 come
  from their notes, measured.
- No sound, motion stage or final render was started. Nothing paid was used, and no "toggleops" tool exists in this
  session.

## Your answers (verbatim; `notes/DIRECTOR_NOTES.md`)
- **D-39:** "from diagonal, transition to vertical, roll back to diagonal before continuing to the golden strand and the
  rest follow"
- **Time for the rolls:** "Add about 2 s (Recommended)"
- **D-40:** "Keep the gold thread (Recommended)"
- **D-41:** "Spread the gradient (Recommended)"
- **D-42:** "Keep for blocking (Recommended)"
- **D-43:** "Keep (Recommended)"
- **D-44:** "Keep the drift (Recommended)"
- **D-45:** "Keep the round iris (Recommended)"

These answer questions. They approve no stage, and `gates.json` holds QC and critic notes only.

## Where it stands (MEASURED unless marked)
- **Length.** 408 frames, 17.0 s. Shot A grew by 48 frames (f1–246); shot B is render 5's, 48 frames later
  (g247–408).
- **The roll (D-39).** The whole wall turns from the keystone's 54.96° to vertical and back, as one rigid wall about the
  gold strand.
  - Out over f150–188 and back over f188–226. The measured angle follows the plan within 0.03° on every sampled frame.
  - Peak turn rate 31.6°/s each way, even over f164–176 and f200–216. It eases in and out over about 12 frames each.
  - Within 2° of vertical for 13 frames (f182–194, 0.54 s). It reaches exact vertical at f188 and does not hold still.
  - The spacing at right angles to the strands matches the plan within 0.02 px on every sampled frame. It grows only
    with the push (9.19 → 10.38 upright → 10.71 px).
  - Strobe: the strands at the frame's corners move at most 0.367 of their spacing per frame (PLAN-ROLL-STROBE, limit
    0.4). A first design at 0.69 read as the corners turning backwards (proof `diag/q1`), so it was not built.
- **The colour (D-41).** One ramp across the frame from #C31A21 at the left edge through the logo's vermilions to
  #FE8F40 at the right. The gold strand keeps its gold.
  - Render 2 places the stops by perceptual (OKLCH) hue. Hue rises 7.3–8.0° in each third of the frame, 0.15–0.17° rms
    off a straight line (f166–226).
  - Render 1 placed them by HSV hue: even in HSV, but in OKLCH its left third spanned 3.4°, the middle 6.7° and the
    right 12.3°. Both critics read its left ~40 % as one red (§4, §5).
  - The colours stay in place across the frame while the strands turn through them, so an upright strand is one
    colour.
  - Critic 9 read render 2's right half as one orange. Measured, its hue still rises evenly there. Where the colours
    sit is D-46, with a third placement as stills.
- **The gather.** f222–242, then the gold strand alone to the cut.
  - Render 2: the last four strands on each side go out in step, 5/5 (f234), 4/4, 3/3, 2/2, 1/1 (f238), then the gold
    strand alone from f239.
  - Render 1 kept one strand more on the left over f230–237. Render 5 left one red strand alone for a frame (its f191).
- **Camera A.** Render 5's push to f160, then a smooth slow-down (f160–190) into a constant creep of 0.050 m/s to the
  cut. It never speeds up again (PLAN-CAM-FLOW 0).
- **Everything else is render 5's.**
  - f1–141 within 2 code values, f104 identical.
  - Shot B within 1 code value, after one swap in render 1 (§3).
- **Checks.** Plan checks 45 of 50 pass. The five fails are render 5's own: SPECTRUM-COVER (D-16), FACE-SAT and
  GLINT-SPILL (unchanged frames), CUT-GREY-A and COMB-SEAM (f105–106 and f116, unchanged). Two checks were amended after
  render 1 (§3). Camera B, media and video-motion results are render 5's, shifted 48 frames (§2.4).
- **Pace.** The roll is now the busiest stretch of shot A: mean frame change 15.9 (peak 22.3 at f161), against 2.4 for
  the transformation and 2.1 for the gather. That is thin lines crossing pixels, not a jump: the largest frame-to-frame
  change of that rate anywhere in f104–246 is 3.7 (f222).
- **Critics.** Two zero-context critics read render 1 and one read render 2 (§4, §5). Their notes are evidence, not
  approval.

## Watch first
- `review/review.mp4`: render 2 at normal speed, 320×180 with a caption band.
- `review/review_x3_view.mp4`: the same, scaled ×3 to 960×540 for viewing. Not a higher-resolution render.
- `review/compare_aligned.mp4`: render 5 | v11 render 2 on v11's clock. Render 5 has no frames for f161–208 (the new
  roll), so that stretch shows its f160 dimmed; from f209 the two line up again.
- `review/compare.mp4`: v11 render 1 | render 2 (the colour and f233–237 only).
- `sheets/`:
  - `v11_roll_f146-230.png`: the roll;
  - `wall_colour_r5_r1_r2.png`: the wall's colour in render 5, v11 render 1 and render 2;
  - `gather_r5_r1_r2_f222-254.png`: the gather in render 5, v11 render 1 and render 2;
  - `wall_colour_options_A_B_C.png`: the three colour placements for D-46 (f166, f188, f223);
  - `v11_key_frames.png`: key frames.

## 1. What v11 does (`V11_DESIGN.md`)
| | v10 render 5 | v11 render 2 |
|---|---|---|
| Length | 360 f, 15.0 s | 408 f, 17.0 s |
| The wall | complete ≈ f153, holds its slant to f176 | complete ≈ f153; rolls to vertical f150–188 and back f188–226 |
| The wall's colour | crimson on the left 60 %, vermilion within ≈ 50 px of the gold strand | one ramp across the frame, even in perceptual hue |
| Camera A | push to the cut, 0.144 m/s at f198 | render 5's push to f160, then a creep of 0.050 m/s from f190 |
| Gather | f176–194; one strand alone at f191 | f222–242; the last four strands per side in step |
| Cut | f198 \| f199 | f246 \| f247 |
| Shot B | f199–360 | g247–408, the same frames |

- **How the roll is made.** The comb's shader turns its lookups about a pivot on the gold strand (the point nearest
  the frame's centre at f188). Nothing slides; the strands, the gold strand and the pulses along them turn together.
- **Why 38 frames each way, at an even rate.** The strobe limit. A 24-frame turn with a held vertical moment moved the
  corners 0.69 spacing per frame. Of the shapes computed on the camera, an even rate between 30 % ramps with the pivot
  at the frame's centre was lowest (0.367).
- **Kept as you answered:** the gold thread from f104 to the cut (D-40), the denoiser switch at f104 (D-42), the striped
  M's level (D-43), the gold strand's drift (D-44) and the round iris (D-45).

## 2. Measured (render 2; recorded in `gates.json` with `gate.py record-qc`)
### 2.1 The new and amended checks
| Check | Render 2 | Render 1 | Limit | Note |
|---|---|---|---|---|
| PLAN-ROLL-STROBE (new) | 0.367 at f161 | 0.367 | ≤ 0.4 | spacing per frame at the corners, from the track and the plan |
| PLAN-ROLL-COVER (new, amended §3) | 1.0, f153–226 | 1.0 | ≥ 0.97 | every planned strand lit along its centre while it turns |
| PLAN-COMB-ANGLE | 0.029° | 0.029° | ≤ 0.5° | against the plan's angle plus the roll |
| PLAN-COMB-EVEN | 0.047 | 0.047 | ≤ 0.08 | spacing, coefficient of variation |
| PLAN-COMB-ONLINE | 1.0 | 1.0 | ≥ 0.97 | f142–236 |
| PLAN-GOLD-TRACE | 0.984 | 0.984 | ≥ 0.95 | the gold strand traceable to the cut |
| PLAN-GATHER-ORDER (amended §3) | 0 (0.89 strand, f234) | 0 (0.65) | ≤ 1 strand | outside in, both sides in step by share of reach |
| PLAN-CUT-MATCH | 0.12 | 0.12 | ≤ 0.5 | the line across f246/f247: 0.03 px offset, 0.12° |
| PLAN-CUT-LOOK | 7 | 7 | ≤ 30 | the line's core colour across the cut |
| PLAN-CAM-FLOW | 0 | 0 | = 0 | camera A never speeds up after its peak (0.720 m/s, f119) |

PLAN-COMB-SWAP was not re-run (no swap render beside v11). f104 is identical to render 5's, which passed it (0 px > 2).

### 2.2 The roll, frame by frame (`diag/check_v11_r2.txt`)
| Frame | 150 | 158 | 166 | 174 | 182 | 188 | 194 | 202 | 210 | 218 | 226 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Angle (measured) | 54.97 | 58.20 | 68.53 | 79.06 | 88.62 | 90.0 | 88.62 | 79.07 | 68.53 | 58.20 | 54.96 |
| Spacing at right angles (px) | 9.19 | 9.60 | 9.96 | 10.19 | 10.32 | 10.39 | 10.44 | 10.51 | 10.58 | 10.66 | 10.71 |

Turn rate (°/s): 12.2 at f156, 29.3 at f160, 31.6–31.7 over f164–176, 12.6 at f184, 0 at f188; the same mirrored on the
way back.

### 2.3 The colour, the gather and camera A
- **Colour, OKLCH hue per third of the frame** (`diag/check_ramp_r2.txt`):

  | | f166 | f188 | f210 | f226 |
  |---|---|---|---|---|
  | Render 2 | 7.3 / 8.0 / 7.8° | 7.7 / 7.9 / 7.4° | 6.8 / 8.0 / 7.4° | 7.3 / 7.3 / 7.3° |
  | Render 1 | 3.8 / 7.5 / 12.5° | 3.4 / 6.7 / 12.3° | 3.7 / 7.5 / 11.2° | 3.9 / 6.6 / 11.3° |

  Ends unchanged: OKLCH 26.9–27.9° at the left edge, 51.4–52.5° at the right.
- **Gather**, lit px beside the gold strand, left / right (render 2): f234 2974 / 3045, f235 2329 / 2445, f236 1696 /
  1774, f237 1100 / 1145, f238 544 / 553, f239 0 / 0.
- **The lone gold strand**, f228–246: on every frame it crosses rows 30 / 90 / 150 at x 223 / 181 / 139, at
  54.94–54.96°. It brightens into the cut: peak luma 232 (f236) → 253 (f246), px above 200 337 → 596.
- **Camera A speed** (m/s): 0.445 (f150), 0.329 (f160), 0.214 (f170), 0.091 (f180), 0.050 from f190 to the cut.
- **Render cost.**
  - Render 1: shot A 403.9 s (median 2.14 s a frame), shot B 68.4 s.
  - Render 2: f142–246 287.0 s, then f222–246 60.3 s.

### 2.4 The other QC (all render 5's, 48 frames later)
- **camera_A** PASS. **camera_B** fails CAM-EASE-ENDS-START (0.30): shot B's move starts already moving, by design since
  v04.
- **cut** PASS. **motion_beams** PASS.
- **media** fails MEDIA-BLACK and MEDIA-FREEZE at render 5's places, +2 s:
  - black 9.92–10.13 s (render 5: 7.96–8.13), the gold strand alone after the gather, one frame longer;
  - black 16.04–16.96 s, the exit;
  - frozen 13.38–13.92 s and 15.21–15.79 s, the lock-up's holds.
- **video_motion** PASS with two warnings. VID-PAN-KICK at g251 and g391 (render 5: f203 and f343).
  - VID-PAN-SPEED peaks at g248: 171.3 %W/s in render 2, 183.9 in render 1, 97.0 at render 5's f200. All three are
    the same picture within 1 code value. Only the film's encode differs.
  - Phase correlation is unstable on a near-black frame with one bright line, so this is the estimator, not motion
    (VERIFIED by the identical input; lesson added). The event is the f200 widening (D-17).
  - Over the roll the estimate stays at or below 1.6 %W/s, because a turn is not a pan.
- **PSE proxy:** at most 2 transitions in any second, peak mean relative luma 0.123 at g252. A proxy, not a certified
  analysis.

## 3. One swap, two amended checks, two changes after render 1
- **g283–284 swapped (shot B, render 1).** The full run's g283–284 had a dark dash on the red pillar: 38 and 61 px more
  than 2 code values from render 5, at most 101 and 145.
  - g282–285 re-rendered alone match render 5 within 1. All 105 new frames f142–246, re-rendered, match the full run
    exactly.
  - The originals are in `diag/fullrun_g283_284/`.
  - Cause not established. It is the same kind of event as render 5's f13–37.
- **PLAN-ROLL-COVER, amended after render 1.** It read 0.9052 at f150.
  - Over f150–152 the roll had turned 0.00–0.03°, and the wall was still unfolding.
  - The same measure on render 5, which has no roll, reads 0.9056 / 0.9577 / 0.9901; v11 reads 0.9052 / 0.9577 /
    0.9893 (VERIFIED, `diag/check_cover_gather.py`).
  - The window now opens at the first frame turned by ≥ 0.1° (f153) and runs every frame: 1.0 throughout.
- **PLAN-GATHER-ORDER, amended after render 1.** It read 1.16 strands at f228, against a limit of 1.
  - The check rounded the frame's reach to whole strands: 18.59 → 19 on the left, 15.31 → 15 on the right.
  - Unrounded, render 1's sides differ by at most 0.65 strand. The side shares (1.0 / 0.83) match the frame's real
    reach ratio (0.82).
  - Both amendments are labelled in `scripts/plan_qc.py`. The results before them are in
    `render1/qc/plan_qc_before_amend.*`. They join D-16.
- **Render 2's colour.** Render 1's critics both saw the left ~40 % as one red. Measured in OKLCH, they were right
  (§2.3), so the same stops were re-placed by perceptual hue. This carries out your D-41 answer: the wall's hue now
  changes evenly to the eye.
- **Render 2's gather end.** Critic 7 ranked second that the left's red strands linger. Measured, the left kept exactly
  one strand more over f230–237. The last four now go out in step by count.
  - Far out, the corners still empty by share of reach, the v10 rule.
  - The right side keeps losing about a strand a frame, with no hold.
- Both changes are in `V11_DESIGN.md` ("Render 2"). Only f142–246 changed: f1–141 and shot B are render 1's frames to
  the code value.

## 4. What the critics saw (OBSERVED by them; their notes are evidence, not approval)
**Render 1, critics 7 and 8** (`render1/review/critic_1.md`, `critic_2.md`).
- **Both:**
  - no dark corners and no missing or doubled strand during the turn;
  - the colours stay in place while the strands turn, and an upright strand is one colour;
  - the cut f246/f247 is invisible;
  - the gold line is the same element from the slash to the cut.
- **Both found the wall's colour two-toned:** the left ~40 % one red, the change to orange near the centre. Confirmed
  in OKLCH; changed in render 2.
- **Their first-ranked problems.**
  - Critic 7: the f247→f248 widening into the keystone pops (shot B, D-17).
  - Critic 8: the spacing tightens ≈ 1.6× upright. Refuted by measurement (§5).
- **Other ranked problems.** Critic 7: the gather ends with the left lingering (changed in render 2). Critic 8: the
  keystone pop, and the exit rushed and out of order (D-25).
- **For your eye at normal speed** (both): whether the corners shimmer at peak turn, whether the upright moment reads
  as a rest or a freeze, the pulses, and the two short states (the gold line alone, the striped M).

**Render 2, critic 9** (`review/critic_3.md`).
- **Its first-ranked problem:** the wall's right half, from the gold strand to the edge, reads as one flat orange,
  with the gradient all in the left half. Render 1's critics saw the opposite: a flat red left.
- **Its other problems.**
  - The shot B rebuild (the keystone pop and tail, beams as confetti, the ragged left piece).
  - The turn's pace, and the gather possibly ending one strand late on the right.
- **Also seen:**
  - no jump, doubling or dark corner during the turn;
  - the spacing fits a rigid wall;
  - an upright hold of about 0.5 s;
  - the gather starting at the farthest corners.

## 5. Their claims, measured
- Render 1: `render1/review/critic_checks.md` (12 claims in the frames v11 changes, 7 in unchanged frames).
- Render 2: `review/critic_checks.md` (9 claims).
- Summary:
  - **Spacing tightens upright: REFUTED.** It matches the plan within 0.02 px and grows only with the push.
  - **Two-tone colour: CONFIRMED in OKLCH; changed in render 2.**
  - **Gather ends one-sided: PARTLY CONFIRMED** (one strand more on the left over f230–237; the last ones went
    together at f238). Changed in render 2.
  - **Gold line jump at f240→241: REFUTED** (the same pixels f228–246).
  - **No brightening before the cut: REFUTED** (peak luma 232 → 253).
  - **Texture step at f151/152 and f216/217: no step** (mean luma and lit area change smoothly; thumbnail moiré,
    INFERRED).
  - **Full speed within 3 frames: REFUTED** (the ease takes about 12).
  - **Corner strobing: below the limit by design** (0.367); your eye at speed decides.
- **Render 2 (critic 9):**
  - "the right half is one flat orange": not in the hue (2.5–2.7° per tenth, right half included), see D-46;
  - "one strand late on the right at f238": REFUTED (1/1);
  - "the return 6–9° short at f223": REFUTED (55.09°);
  - "the gold strand slides 20 px": 6 px, smooth.
- **Shot B items** (the f248 pop, beams as debris, the grey V at f297, the glint spill, the rushed exit) and the
  opening items (f19 tint, f25→26) are in frames v11 does not change.

## 6. Lessons added this round (`lessons/entries/2026-12-03-*`)
- A wall of thin lines rolling in its plane strobes backwards above about half a spacing per frame at the frame's
  corners (cause verified by proof q1).
- Place a colour ramp's stops by perceptual hue (OKLCH), not HSV (verified: render 1 vs render 2).
- A both-sides-alike check that rounds the frame's reach to whole strands can fail a gather that is in step (verified).
- Open a move's check where the move starts to act, not where its keys start (verified on render 5).
- Phase-correlation pan speed is unstable on a near-black frame with one bright line (verified).
- Updated:
  - "Check the unchanged frames after every full render", with the second occurrence (g283–284);
  - "Both sides alike is judged on screen", with the refinement: by reach far out, by count near the axis.

## 7. Open decisions (yours)
**Answered 3 Dec 2026, after delivery** (`notes/DIRECTOR_NOTES.md`; answers, not approvals): D-46 "B, as delivered
(Recommended)" and D-47 "Keep as built (Recommended)". Render 2 stays the current blocking; nothing was rebuilt.
The two entries below are kept as they were put.

- **D-46 (answered: B), where the colours sit across the wall.** All three keep the same brand stops and end colours; see
  `sheets/wall_colour_options_A_B_C.png` (f166, f188, f223).
  - **A, render 1:** stops by HSV hue. Two critics read the left ~40 % as one red. In OKLCH its left third spans 3.4°
    of hue.
  - **B, render 2 (as delivered):** stops by OKLCH hue. Hue rises about 2.6° in every tenth of the width. One critic
    read the right half as one orange. Measured, the right half carries 48 % of the colour change; at 320 px a ±4 %
    per-strand brightness jitter can mask its smaller steps (INFERRED).
  - **C, stills only:** stops by equal perceived difference (OKLab ΔE). More width for the deep crimson on the left
    and for the oranges on the right. One render of f142–246 (about 5 min) if you choose it.
  - At 320 px the differences are subtle. The ×3 view and the sheet show them best.
- **D-47 (answered: keep), the roll's timing.** As built: 38 frames out and 38 back at 31.6°/s peak, through vertical without a
  dead hold (within 2° for 0.54 s). It is now the busiest stretch of shot A.
  - Keep it.
  - Or add a held upright beat (for example 12 frames, film 17.5 s).
  - Or turn more slowly over longer legs. A shorter turn would break the strobe limit (0.4 spacing per frame at the
    corners).
- **D-17 (open), the join f247→f248.** All three v11 critics name it, critic 7 ranks it first, and both critics of v10
  render 5 named it too. It reads as a pop: a third-width slab in one frame, ×7 brightness, and a tail of the
  line below it to f253. I recommend this as the next revision before sound. It is shot B, unchanged since v09.
- **The beam build, f258–283** (shot B; render 5's f210–235). Critics 7 and 9 read the beams as debris or confetti,
  and the left piece landing ragged.
- **The exit, D-25** (critic 8's third). The letters and faces overlap at f385–387, and departure takes about a third of
  the arrival time.
- **The two short states**, the gold line alone (≈ 5–7 frames) and the striped M (≈ 4–7 frames), unchanged since render
  5. Each frame added to them comes out of the wall or lengthens the film.
- **D-4, the length.** Your "Add about 2 s" makes the theatrical cut 17.0 s.
- **D-16 (open, extended):**
  - the two checks amended after render 1 (ROLL-COVER window, GATHER-ORDER reach);
  - the PROPOSAL limits of PLAN-ROLL-STROBE (0.4) and PLAN-ROLL-COVER (0.97);
  - the earlier items (SPECTRUM-COVER for thin strands, COMB-SEAM, CUT-GREY-A, CUT-LEAD, WINDOW-TEXTURE, FACE-SAT).
- **Unchanged and still open:** D-32, D-33, D-27, D-28, D-23, D-20 and D-22. V32 is superseded by your D-40 answer
  (keep the gold thread). D-35–D-38 concern v09 only.
- **Next stage.** You named sound as the next step. Sound, the motion stage (480×270, with blur) and a final render
  all wait for your own words.
