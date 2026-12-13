# MICAF ident 01: Direction A "Light in the cut", blocking v10 (V36, the comb)

**Status (3 Dec 2026): nothing is approved.** This is v10's fifth render, the one to watch.
- Renders 1–4 are kept in `render1/` to `render4/`. Render 4 was never shown to you.
- Every render was measured.
- Two zero-context critics read render 2, two read render 4, and two new ones read render 5.

**Your words.** With v09's frame f103 attached:

> "let's do one more round of iteration before the sound . at this point of the video where the strands are about to
> burst forth, this is how i want it. i want the 'M" or this image attached to seamlessly transition into the strands
> of evenly spaced vertical or diagonal strands of colored lights wihch also seamlessly transitions into the next
> frames. let the transitions be smooth, seamless and beautiful to the eye of the viewer. you are at liberty to make
> one more reference to our reference. you the toggleops mcp and all skills and superpowers you may need to come up
> with a more elegant and professionally delivered animated ident. consider this to be our last iteration if the
> outcome is clean and professional comparable to the hollywood standard that we envision."

- **Not an approval.** I took this as a go-ahead to revise. It approves no stage. It does not start sound, the motion
  stage (480×270, with blur) or a final render. `gates.json` holds QC and critic notes only.
- **"The last iteration if the outcome is clean and professional."** Whether it is clean and professional, and
  whether it meets the standard you envision, is your judgement. I do not call it Hollywood, approved or final.
  - This is a 320×180 blocking proof with flat brand colours and no bevels.
  - Finish, motion blur and sound cannot be judged from it yet.

## Where it stands (MEASURED unless marked)
- **f1–103 are v09's.**
  - Your f103 matches v09's within 4 code values, with 3 px above 2.
  - f1–102 and shot B (f199–360) match within 2.
  - One fix was needed after the full run: f13–37 came out different from v09 (up to 67 code values) and were
    re-rendered alone (§3).
- **The M becomes its strands with no visible swap.** At f104 the strands' own shader redraws the M on a copy of its
  solid. That frame differs from f104 rendered with the M kept by at most 1 code value, with 0 px above 2
  (PLAN-COMB-SWAP).
- **The transformation now takes about 2.1 s, not 1.1 s** (f103 to the complete wall). Both critics of render 4 ranked first that it went by too fast to
  read. Render 5 slows only the comb's clock (§1, §2.2):
  - **The cut clears** over f103–108 (render 4: mostly over f104–105).
  - **The gold strand** narrows out of the face over f104–112 and runs out to the frame's edges over f108–116
    (render 4: edge to edge by f110 after one frame).
  - **The M stripes band by band, outward from the gold strand, on both sides** (MEASURED, §2.2). Each 10-px band
    goes about 3 frames after the one inside it. The striping runs over f116–134; render 4 striped the whole face in
    f113–116.
  - **The strands unfold** past the outline over f134–152 (render 4: f117–130).
  - **The wall** is complete from about f153 (render 4: f130). It holds to the gather at f176.
- **The v10 checks: 10 of 11 pass.**
  - PLAN-COMB-SEAM fails at one frame, f116: 3 of 85 px, share 0.035 against a limit of 0.03.
  - Those pixels are the edges of face bands that have not narrowed yet, beside the gold strand (§2.1).
- **The plan checks: 44 of 49 pass.**
  - SPECTRUM-COVER (0.25) fails by design (D-16).
  - FACE-SAT and GLINT-SPILL fail as in v09, in unchanged frames.
  - CUT-GREY-A finds 2 frames (f105–106) against a limit of 1. Those are the clearing's soft front, one frame longer now
    that the clear is slower (§2.1).
  - COMB-SEAM, as above.
- **Pace.** The strand act changes 3.6 code values a frame on average and peaks at 9.6 (f152), with no frame-to-frame
  jump. Render 4: 6.5 and 14.8. v09's burst and turn: 22.5 and 58.2.
- **What did not change.** The gold strand's slow drift is VERIFIED as the push's scale (D-44, new). Shot B and the
  f199→f200 widening are unchanged (D-17, open).
- **Two new zero-context critics read render 5** (§4, §5). Their notes are evidence, not approval.
  - Both saw no stall and no frame-to-frame jump in the transformation.
  - Their first-ranked problems are in shot B, unchanged from v09: the f200 widening and the beam build.
  - Both still find the gold line alone and the striped M short, at 5–6 frames each. That needs your eye at
    normal speed.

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
- **"Smooth, seamless and beautiful to the eye"**: I read this as each step being long enough to be seen, overlapping
  the next with no stall.
  - The reference's grammar (NF_01) holds one hairline alone for 1.13 s, then goes from 1 to 45 strands over 1.7 s.
  - Render 5 gives the gold strand 0.5 s from its first narrowing to the frame's edges, then 0.75 s to stripe the M,
    then 0.75 s to unfold.
  - f1–103 and the cut are fixed, so the time came out of the full wall's hold: 1.0 s now (render 4: 1.9 s).
- **Dropped:** v09's radial burst, the tunnel, the vanishing point's crossing, the turn and the roll. D-35–D-38 were
  about those elements, so they do not apply to v10. They stay yours to close for v09.

## Things I must say plainly
- **No "toggleops" tool exists in this session** (as at v05, D-12). I could not use it.
- **"All skills and superpowers" does not authorise paid generation.** Nothing was generated with Kling, Seedance,
  Higgsfield or any other paid service. Every pixel is Blender, built by script, Cycles CPU, headless, under
  `nice -n 19`, one job at a time.
- **The reference.** I re-read NF_01's verified principles and used its grammar and measured timings only, never its
  images or its mark:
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
  - `transition_v09_r4_r5.png`: the moment you pointed at, f103–160, with rows v09, render 4 and render 5;
  - `unfold_v10.png`: render 5, f104–160, every second frame;
  - `gather_cut_v09_v10.png`: the gather and the cut, f176–206, with rows v09 and v10;
  - `v10_keys.png`: 24 key frames, f96–206.
- `V10_DESIGN.md` covers the design beat by beat, the proving checks and every proof.
- `diag/` holds every proof and test named here.

## 1. What v10 does (render 5; V36, `V10_DESIGN.md`)
| Frames (s) | What happens |
|---|---|
| f1–103 (0–4.25 s) | v09, unchanged |
| f103–108 (4.25–4.46 s) | **The cut clears from its centre outward.** Its last white lingers to f115, and its glow fades with it (halo 86.6 → 41.2) |
| f104 | **The swap.** The strands' shader now draws the M on a copy of its own solid, with its own surface |
| f104–112 | **One line first.** A band of the M's face along the Bridge's centre line narrows into the gold strand |
| f107–116 | The cut's edges take on the M's red and orange (f107–110), then fade (f110–116) |
| f108–116 (4.46–4.79 s) | The gold strand runs out to both edges of the frame |
| f116–134 (4.79–5.54 s) | **The striped M.** From the gold strand outward, band by band, both sides, the faces narrow into evenly spaced strands; the V and slashes stay as gaps |
| f134–152 (5.54–6.29 s) | **The unfold.** The strands grow along their length past the M's outline until they fill the frame |
| f140–176 | Faint pulses rise along the strands (f140–152), and the gradient widens across the wall (f142–166) |
| f153–176 (6.33–7.29 s) | **The wall.** Even 55° strands, red on the left, orange on the right, gold between; the push slows |
| f176–194 | **The gather.** The strands go out from both frame edges inward, both sides in step, faster at first |
| f188–198 | **The swell.** The lone gold strand brightens into the cut |
| f198 \| f199 | **The cut** to shot B's first frame, unchanged |

- **Camera A** is unchanged from render 4:
  - v09's path to f103;
  - then one quartic speed profile, peaking at 0.720 m/s at f119 and falling to 0.144 m/s at f198.
- **Rendering.**
  - The strand act, f104–198, renders at 64 samples without the denoiser. At 4 samples the denoiser pushed 1.5-px red
    strands to R 255 (VERIFIED, `diag/nodenoise`).
  - Shot A took 235 s and shot B 60 s.

## 2. Measured (all MEASURED; recorded in `gates.json` with `gate.py record-qc`)

### 2.1 The v10 proving checks
| Check | v09 | Render 2 | Render 4 | **Render 5** | Rule |
|---|---|---|---|---|---|
| PLAN-COMB-SWAP: px of f104 more than 2 from f104 with the M kept | — | 0 | 0 | **0** ✔ | ≤ 20 |
| PLAN-COMB-ANGLE: median strand angle − 54.97° (AMENDED) | 73.8 | 0.007 | 0.007 | **0.011** ✔ | ≤ 0.5 |
| PLAN-COMB-EVEN: coefficient of variation of the spacing | 1.03 | 0.034 | 0.034 | **0.035** ✔ | ≤ 0.08 |
| PLAN-COMB-ONLINE: share of lit px on a planned strand | 0.039 | 1.0 | 1.0 | **1.0** ✔ | ≥ 0.97 |
| PLAN-COMB-SEAM: lit px off every strand at the M's outline, f116–134 | 0.57 | 0 | 0 | **0.035** ✘ (f116 only) | ≤ 0.03 |
| PLAN-GOLD-TRACE: share of gold px on the gold strand, f110–198 (AMENDED) | 0 | 1.0 | 1.0 | **0.984** ✔ | ≥ 0.95 |
| PLAN-CUT-MATCH: the line's offset / angle across the cut | 0.13 | 0.12 | 0.12 | **0.12** ✔ | ≤ 0.5 |
| PLAN-CUT-LOOK: its core colour across the cut | 66 | 7 | 7 | **7** ✔ | ≤ 30 |
| PLAN-GATHER-ORDER: outside-in, both sides in step (AMENDED) | 13 | 1.74 ✘ | 0 | **0** ✔ | 0 |
| PLAN-COMB-CLIP: share of red px past the brand level | 0.388 | 0.001 | 0.002 | **0.011** ✔ | ≤ 0.02 |
| PLAN-CAM-FLOW: frames after camera A's peak where it speeds up | 0 | 0 | 0 | **0** ✔ | 0 |

Render 1's and render 3's values are in `render1/qc/` and `render3/qc/`. v09's GATHER-ORDER (13) was measured under the
rule as first written.

**All limits are PROPOSALS.** Four checks have been AMENDED, each with a test or a measurement. All four are still
yours to close (D-16).
- **COMB-ANGLE.** The structure tensor reads thin anti-aliased lines up to 1.5° off (`diag/angle_test.txt`). It now
  fits each strand's principal axis.
- **GOLD-TRACE.** The colour gate counted the cut's white rims as gold (`diag/gold_trace_test.txt`). It now needs a
  saturation of at least 0.3.
- **GATHER-ORDER.** It now compares each side as a share of its own reach to the frame's edge: the frame reaches
  199 px left and 165 px right of the gold strand.
- **The wall windows (AMENDED before render 5 was rendered).** COMB-ANGLE, COMB-EVEN and COMB-ONLINE now start once
  every face band has narrowed.
  - That is comb_clock ≥ 0.85 m: f142 in render 5, against f119 in render 4.
  - They never start before f130 (ANGLE, EVEN) or f126 (ONLINE).
  - Render 4's windows are unchanged by this rule.

**The two new fails, read at 4× (OBSERVED, MEASURED).**
- **COMB-SEAM at f116.**
  - The check counts lit px beside the gold strand on the M's outline once the gold band has narrowed.
  - At f116 the gold band has narrowed, but its neighbours have not yet started.
  - An unnarrowed band reaches 1 px past half the spacing by design, so 3 face-coloured px sit 3.1–3.6 px from the gold
    line. They are orange at the top and red at the bottom.
  - From f118 the reading is 0.
  - This state never fell inside the window in render 4.
- **CUT-GREY-A at f105–106** (196 and 170 neutral px).
  - At 4× the cut clears white → black behind a soft iris front, with no grey fill.
  - The front's softness also shapes f101–103, which are yours and unchanged. A slower clear shows it one frame longer.
  - Render 5's first run held the rims to f112. They showed as bright red slivers and failed COMB-SEAM at f116 (0.153).
    The rims now fade over f110–116 (`diag/render5a_qc/`).

### 2.2 The transformation, frame by frame
Regions:
- **Mark box:** x 95–230, y 55–155.
- **Cut:** the cut's interior from render 4's f112. Camera A is identical, so the same pixels apply.
- **Outline:** the M's outline from f102.

| Frame | 103 | 104 | 105 | 106 | 107 | 108 | 110 | 112 | 114 | 116 | 118 | 120 | 124 | 128 | 132 | 136 | 140 | 146 | 152 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| White px in the cut, render 4 | 440 | 316 | 121 | 45 | 17 | 3 | 0 | | | | | | | | | | | | |
| **White px in the cut, render 5** | 440 | **359** | **200** | **95** | **46** | **12** | 0 | | | | | | | | | | | | |
| Halo luma, render 4 | 86.6 | 80.2 | 58.1 | 44.9 | 40.1 | 39.2 | 33.8 | | | | | | | | | | | | |
| **Halo luma, render 5** | 86.6 | **84.0** | **70.3** | **55.1** | **46.5** | **41.2** | 33.7 | | | | | | | | | | | | |
| Lit px outside the outline, render 4 | 0 | 0 | 0 | 3 | 5 | 115 | 716 | 817 | 897 | 904 | 2547 | 5326 | 12524 | 17438 | 18121 | 17648 | 17185 | 16526 | 15900 |
| **Lit px outside the outline, render 5** | 0 | 0 | 0 | 3 | 5 | **13** | **222** | **574** | **949** | **1207** | 1413 | 1591 | 1699 | 1807 | 1791 | 2136 | 3707 | 8803 | 15725 |
| Share of the face gone dark (gaps), render 4 | 0 | | | | | | 0 | 0 | .22 | .46 | .47 | .49 | .53 | .57 | .59 | .60 | .61 | .61 | .61 |
| **Share of the face gone dark (gaps), render 5** | 0 | | | | | | 0 | 0 | .01 | **.08** | **.10** | **.16** | **.35** | **.52** | **.60** | .62 | .61 | .61 | .61 |

What the table shows:
- **The gold strand** runs out from f108 to f116: the lit px outside the outline go 13 → 1207, and that is the strand
  alone.
- **Band by band.** The first frame each part of the face goes dark, by 10-px band of distance from the gold strand
  (median):
  - left: f120, f122, f126, f128, f131, f135 going outward;
  - right: f122, f125, f128, f131.
  - In render 4 every band went within f114–118.
- **The striped M is complete over f132–136.** The unfold then takes the lit px outside the outline from 2136 (f136) to
  15725 (f152).
- **The striped M still dims (D-43), but gradually now.** Mean luma in the mark box goes 55.3 (f103), 44.2 (f116),
  31.3 (f126), 24.3 (f134). Render 4 went from 55.3 to 21.5 within f103–116.
- **The whole frame's change** (mean |Δ| a frame):
  - f104–110: 1.0–1.1.
  - **f111–117: 0.70–0.83, the quietest stretch.** The gold strand is running out alone while the cut's edges fade.
    Whether it reads as a held breath or a stall is for normal speed.
  - It then rises without a dip: 1.1 (f118), 1.5 (f130), 2.5 (f140), 9.6 (f152).
  - It eases to 4.2 at f186. The largest rise between frames is 8.74, at f200 in shot B (as in render 4).

### 2.3 The wall, the gather and the cut
- **f167–198 are identical to render 4** (0 code values), so the gather, the swell and the cut below are render 4's
  numbers.
- **The gold strand drifts right by 13.8 px over f110–198, smoothly.**
  - At the bottom row it moves from x 105.3 to 118.9.
  - Its speed is 0.19–0.22 px a frame over f110–150, slowing to 0.05–0.13 over f180–197.
  - Its angle reads 54.96°–54.99° on every frame from f116.
  - **Cause VERIFIED:** camera A keeps its aim point on one pixel, which sits 19.1 px (perpendicular) from the strand.
    The push enlarges the picture ×1.591 by f198.
    - Fitted from f110 and f198 only, it predicts −9.2 / −12.6 / −15.2 px at f130 / f150 / f170. Measured: −9.3 /
      −12.7 / −15.2.
    - It is not a sideways camera move.
  - Its end point is fixed by shot B's first frame (PLAN-CUT-MATCH 0.12 px), so this move has to happen somewhere
    before the cut (D-44).
- **Colour across the wall** (render 4 at f150; render 5 reaches the same colours by f167). Along a line across the
  strands the hue rises without a step: 358.7° at the far left, 2.0° at −64 px, 9.8° at −9 px, gold 39.5°, 13.6° at
  +9 px, 20.3° at +55 px, 25.0° at +138 px. Vermilion (5–15°) lies within about 45 px of the gold strand (D-41).
- **The gather.** Each side's farthest lit strand as a share of its reach to the frame's edge, left / right:
  - f182: 0.74 / 0.71;
  - f184: 0.53 / 0.52;
  - f186: 0.32 / 0.33.

  The gold strand is alone from f192.
- **The swell.** Within 6 px of the line, from f188 to f198:
  - peak luma 230.5 → 252.7;
  - px above 200: 338 → 596.
- **The cut.** From f198 to f199:
  - offset 17.36 → 17.33 px;
  - angle 54.95° → 54.83°;
  - core colour 255/255/216 → 255/255/223.
- **f199→f206, the widening (unchanged, as v09).**
  - Mean luma: 4.94, 14.66, 22.36, 28.87, 34.03, 37.56.
  - Bright px (luma > 150): 652 → 3072 → 5038 → 6516 → 7472 → 7930.
  - The strand does widen over five frames, but 33 % of the growth lands in the first frame (D-17).

### 2.4 The other QC
- **Camera A:** PASS.
- **Camera B:** CAM-EASE-ENDS-START fails (0.302), as in v09; shot B is unchanged.
- **Cut and beams' motion:** PASS.
- **Video motion:** PASS, with two warnings.
  - VID-PAN-SPEED: 97.0 %W/s (render 4: 271.5).
  - VID-PAN-KICK at f203 and f343.
  - f343 is in frames that match v09 within 1. INFERRED: the estimator is reading the hairline retracting in the exit.
- **Media.**
  - The freeze window is v09's: 11.375–11.92 s, the hold.
  - The exit black is v09's: 14.04–14.96 s.
  - One black window, 7.958–8.125 s: the lone thin strand on black.
- **Flash proxy (not certified):** at most 2 transitions in any second; peak 0.123 at f204.
- **Plan checks against v09:**
  - JOIN-LUMA 2.5 → 0.36;
  - READABLE 56 → 72 frames;
  - ENTRY-STEP 6.3 → 2.04;
  - JOIN-MATCH 0.79 → 0.88;
  - CUT-LEAD 8 → 0;
  - BAR-RED-SAT 0.81 → 0.86;
  - SPECTRUM-COVER 0.59 → 0.25 ✘ (D-16);
  - CUT-GREY-A 0 → 2 frames ✘ (§2.1).

## 3. Render 1 → 5 (MEASURED)
- **Render 1 → 2: the rims.** Render 1's cut rims read as grey bars at f111–113 (OBSERVED). They now take on the
  brand colours before they fade. Near-neutral px in the mark went from 63–378 to 0 (`diag/p7`).
- **Render 2 → 3: the critics' rhythm and the gather** (`render2/review/`, two critics, checks in `critic_checks.md`).
  - Both critics' first problem, a stop-start transformation, was CONFIRMED.
  - So was the gather emptying the upper left first.
  - The fixes: the iris continues after f103, the unfold starts as the last bands narrow, and the gather is timed per
    side.
- **Render 3 → 4: the rims' half-tint.** Render 3 failed GOLD-TRACE at f110 (0.582): rims half-way from white to
  orange read pale peach beside the gold strand. They were re-timed (`diag/p9`).
- **Render 4 → 5: the transformation slowed** (`render4/review/`: two critics; claims checked in
  `critic_checks.md`).
  - **Both ranked first** that f102–117 went by too fast to read. CONFIRMED (MEASURED):
    - the cut's white went 440 → 121 px over f103–105;
    - the gold strand went 17 → 266 px in one frame and was edge to edge by f110;
    - the whole face's gaps opened in f113–116, with no order by distance from the gold strand;
    - the striped M lasted 2 frames.
  - **The fix.** Render 5 keeps every clock-metre threshold of the comb and changes only its clock's pace (PCHIP keys).
    It also lengthens the clear's last part to f115 and moves the pulses and the widening after the unfold.
  - **Proved first.** Proof `diag/p10` rendered every frame f100–166.
  - **The rims.** The first full run held the rims to f112, and they showed as bright red slivers (COMB-SEAM 0.153 at
    f116). They now fade over f110–116.
  - **f13–37.** The second full run's f13–37 came out different from v09 (up to 67 code values) for a reason not
    found. The same frames rendered alone match v09 within 1, so they replace the full run's copies, which are kept in
    `diag/fullrun_f13_37/`. After the swap, f1–102 match within 2. The cause is SUSPECTED, not verified, and is
    recorded as a lesson.
  - **Their other claims:**
    - The gold line's drift: CONFIRMED, and the cause VERIFIED (§2.3).
    - The f199→f200 pop: CONFIRMED as front-loaded (§2.3).
    - A dark blob leaving the V at f104: NOT CONFIRMED. At most 17 dark px on the face, as v09. The round shape is the
      iris.
    - A lopsided gather: NOT CONFIRMED (GATHER-ORDER 0).

## 4. What the two critics saw in render 5 (OBSERVED by them; their notes are evidence, not approval)
The critics are `review/critic_1.md` (critic 5) and `review/critic_2.md` (critic 6). Each read only the brief, the
every-frame strips (160 px per frame), the contact sheet and the motion plot. Neither saw the video.

**Their first-ranked problems.**
- **Critic 5: f199→f200.** The strand pops into a wide slab with a tail in one frame, the largest brightness jump in
  the film, one frame after an invisible cut.
- **Critic 6: f211–240.** The beams read as scattered dashes, and the pieces sit with frayed, streaked edges that spill
  past the outline. This lands "just as the mark should look most precise".
- Both are in shot B, which v10 keeps exactly as v09.

**On the transformation.**
- Both saw no stall, and no jump or flicker between consecutive frames in f115–160.
- Both saw the order they were asked about: the gold line runs out edge to edge (f108–115), stands alone with the solid
  mark (f115–120), and the M stripes outward from it in its own colours with its V and slash gaps kept (f121–136). Then
  the strands grow past the outline into the wall (f137–153).
- Critic 6 read it as "the faces turning into strands, not as a pattern laid over them". Critic 5 read it as "a black
  slatted mask laid over solid faces".
- Both found the two moments to read too short at 5–6 frames each, the gold line alone and the striped M, and asked
  for this to be judged at normal speed.
- Both read the clearing at f103–106 as a round hole rather than the cut's shape.
- Both found the gold line looks drawn on rather than narrowing out of the face.
- Both read the wall as two tones, and the gather's black as opening on the left first, with one red strand left at
  f191.
- Both were unsure whether the strands' slant changes at f164, and asked for it to be measured.

**Also noted, in unchanged frames:**
- f19 pink;
- the f25–27 snap;
- the f46 bar;
- the push that does not read as accelerating;
- the f249 grey V;
- the glint's haze;
- the fast exit and its fragments;
- the pan jitter in f203–232.

## 5. Their claims, measured (`review/critic_checks.md`)
- **REFUTED:** the slant change. The gold line reads 54.96°–54.99° on every frame f116–198, and the strands
  54.956°–54.964°.
- **CONFIRMED, by design:**
  - The round clearing. It is the iris, and it starts in your f102–103 (D-45, new).
  - The order, which goes by distance from the gold line. The red face lies beyond the cut's gap, so it goes later.
  - The two 5–6-frame states.
  - The wall forming at shot A's fastest rate (9.59 at f152).
- **PARTLY CONFIRMED:**
  - **The gold band** does narrow, 6.0 → 1.8 px over f108–113, but it starts only one strand-spacing wide.
  - **Each face band** narrows through intermediate widths over about 4 frames (lit share 0.92 → 0.73 → 0.28). At
    strip size those frames are lost.
  - **The wall's hue.** The left 60 % of the left side is one crimson (−1.5°). Vermilion lies only within about 50 px
    of the gold strand (D-41).
- **The gather.**
  - Each side's lit area stays within 0.02 of the other's share of its own f180 area through f190.
  - At f191 one strand (137 px) remains on the left for one frame (CONFIRMED).
  - The left's black corner opens larger because the left side reaches 199 px against 165 px (INFERRED from geometry).
- **NOT CONFIRMED:** "no brightening". Peak luma within 6 px of the line rises 230.5 → 252.7 over f188–198; it is
  subtle by design.
- **Unchanged frames.** The f200 pop and the beam build are raised again (four of the six v10 critics named the beam
  build). They are shot B (D-17 and the unchanged list in §6).

**No further render.** None of the claims about f104–198 is a defect I can fix inside v10's scope without your
direction. Each is listed in §8.

## 6. Left as they are, for you (OBSERVED unless marked)
- **D-44 (new), the gold strand's drift.** It moves 13.8 px right over f110–198, smoothly (VERIFIED cause, §2.3). Two
  ways to remove it:
  - Change shot B's opening framing so its first line sits where shot A's strand starts. That would change shot B.
  - Pivot camera A's push on the strand from f103. That would make the line jump at the cut unless shot B moves too.
- **D-17 (open), the join.** At f199→f206 the strand widens into the keystone in five frames, with a third of the
  growth in the first one. A softer start would change shot B.
- **D-41, the wall's colour.** The hue is continuous (MEASURED, §2.3), but vermilion lies only close to the gold
  strand, so the wall reads as two tones.
- **D-43, the striped M's level.** The striped M is darker than the solid one (mean luma 55 → 24), now over f116–134
  rather than six frames.
- **D-42, the switch at f104.** The strand act renders without the denoiser from f104, so edges turn crisper there
  (802 px change by more than 10 code values, `diag/p6` vs `diag/p4`).
- **D-45 (new), the clearing's shape.** The cut's white clears as a round iris from its centroid (f103–106). It starts
  in your f102–103, so I left it (§5).
- **The gather's last frame.** One red strand (137 px) remains on the left at f191, for one frame (§5).
- **The wall's motion.** It expands from the push's aim point, and its outermost strands move up to about 1.5 px a
  frame. Whether that reads as crawl at 320 px needs normal speed; motion blur in the motion stage would change it.
- **Unchanged from v09, and raised again by the critics:**
  - the push before f103 reading as a hold;
  - the hairline's pink frame at f19 and its snap to the V at f25–27;
  - the fill's vertical leading bar at f46–52;
  - the beams that read as dashes, and the frayed pieces, f209–240;
  - the grey V at f249;
  - the glint's spill;
  - the short exit and its fragments, f331–339;
  - the colour of the opening mark against the lock-up's.

  These sit under the open decisions D-17, D-20, D-22, D-23, D-25, D-27, D-28, D-32 and D-33. None was changed without
  your words.

## 7. Lessons added this round (`lessons/entries/2026-12-03-*`)
Cause verified:
- At 4 samples the denoiser overshoots thin emissive lines past their colour; measure clipping with it off first.
- Swapping a ray-aligned solid for a flat polygon is visible; swap in a copy of the solid with the same surface.
- macOS `seq -s,` leaves a trailing comma; build frame lists in Python.
- The structure tensor misreads thin anti-aliased lines by up to 1.5°; fit each strand's principal axis.
- A white additive rim faded over a dark gap reads grey; tint it to the surface's colour first.
- A glow fed by a clearing interior collapses faster than the clearing; measure the halo, not the key.
- A delay that separates two beats reads as a stall at 24 fps; overlap the next beat's start.
- "Both sides alike" is judged on screen; an off-centre axis needs each side timed to its own reach.
- A push aimed off a line moves the line outward by its offset times the scale change.
- A transformation driven by one clock can be slowed by retiming the clock alone.

Cause suspected:
- After every full render, compare the unchanged frames: one run's spark frames came out different.

## 8. Open decisions (yours)
- **D-39 (new), diagonal or vertical.** The strands run at the keystone's 55°, so no roll is needed into shot B.
  Vertical is one plan value plus a 35° roll before the cut.
- **D-40 (new), the gold strand to the cut.** v10 carries it from f104 to shot B's first line. That overlaps V32,
  which you answered "Not now". Keep it, or end the gather on any strand?
- **D-41 (new), the wall's colour.** Keep it (crimson left, orange right, vermilion near the gold strand), or spread
  the vermilion wider (`COMB_CRIMSON`, `COMB_WIDE`). One render of shot A.
- **D-42 (new), the switch at f104.** Keep it, or render all of shot A at 64 samples without the denoiser (about
  +5 min). That would change f1–103 by render noise only, but your f103 would then differ from v09's by noise.
- **D-43 (new), the striped M's level.** Keep it, or brighten the face's strands within the brand level while it
  stripes.
- **D-44 (new), the gold strand's drift** (§6). Keep it as the push's natural scale, or move it into shot B's opening.
- **D-45 (new), the cut's clearing shape.** The white clears as a round iris from the cut's centroid, as v09 began it
  in f101–103 (your frame). It could follow the cut's shape instead, but that changes f102–103.
- **The gather's last frame.** At f191 one red strand remains on the left for one frame. It can be removed by
  re-timing the per-side gather; that is a few frames of shot A.
- **The beam build, f209–240** (shot B, unchanged from v09). Four of the six v10 critics named it, and one ranked
  it first. Changing it would be a shot B revision.
- **The pace of the transformation.** Render 5 spends about 2.1 s on it and 1.0 s on the full wall; render 4 spent 1.1 s
  and 1.9 s. Each step can be moved earlier or later by a clock key, but every frame added to the transformation comes out
  of the full wall, because the cut is fixed.
- **D-16 (open, extended).** The rules for:
  - SPECTRUM-COVER for the comb's thin strands;
  - the four amended v10 checks (COMB-ANGLE, GOLD-TRACE, GATHER-ORDER, the wall windows);
  - COMB-SEAM at the "gold strand alone" state;
  - CUT-GREY-A for a slower clear;
  - CUT-LEAD, WINDOW-TEXTURE and FACE-SAT, as before.
- **D-17 (open), the join.** Now with the measured front-loaded widening (§2.3).
- **D-35–D-38** concern v09's burst and turn, which v10 does not use. They stay yours to close if you return to v09.
- **Unchanged and still open:** V32 ("Not now"; see D-40), D-32, D-33, D-25, D-27, D-28, D-23, D-20 and D-22.
- **Next stage.** You named sound as the next step. Sound, the motion stage (480×270, with blur) and a final render
  all wait for your own words.
