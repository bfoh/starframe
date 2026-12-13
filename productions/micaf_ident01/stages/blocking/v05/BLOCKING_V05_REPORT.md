# MICAF ident 01: Direction A "Light in the cut", blocking v05 (V8–V13 on top of v04)

**Status (1 Dec 2026): nothing is approved.**
- **The Director's words.**
  - To "Build v05 with V8–V12, using V8-a?" the answer was **"Yes, build v05"**.
  - Then, with the Netflix ident attached again: **"study it carefully frame by frame, especially the strands of
    colors and how they come about , move and transition. use the toggleops and other skills to get these and
    replicate similar for our project"**.
- **Not an approval.** Both are go-aheads to study and revise, not approvals of any stage. `gates.json` holds QC
  and critic notes only.
- **What this is.** A 320×180 blocking proof, with flat brand colours and no bevels.
- **The design.** `v05/V05_DESIGN.md`: V8–V12 as designed after v04, plus **V13, the strand act**. It also says
  what stays unchanged because it is still your decision: D-25, D-16, D-17, D-20, D-22, D-23.
- **The trademark line holds.** No N, no ribbon, no Netflix red or blue/violet, no upright end wall, no "ta-dum".
  The strands roll to the Bridge's angle (53.7°) in MICAF's own palette.
- **Where it stands.** The strand act passes its 5 proving checks against NF_01. Both critics' main problem is that
  the cut never reads as a dark window before the strands. That is VERIFIED: the rims' glare floods it, and lower
  rims were tested on single frames (§5, §6.5; V20).

**On "toggleops".** No tool called toggleops is connected in this session; it was searched for again today and
nothing was found (as on 30 Nov, BRIEF Q-12 / PLAN D-12). Higgsfield's video analysis was not used because it
spends credits, and no paid generation is authorised. The study used ffmpeg, frame-by-frame measurement scripts and
the cinematic-ident study method. If toggleops is a tool you want used, it needs to be connected to this app first
(D-12).

## 1. The study: how NF_01's strands come about, move and change
The full study is
`KNOWLEDGE_BASE/MASTER_IDENT_REFERENCES/NF_01_netflix_ident/4_verified_principles/ANALYSIS.md`.
- **The recording.** Every frame of your recording was extracted with its timestamp: 990 frames, 489 of them unique
  in the ident.
- **Preparation.** The frames were turned upright and cropped to the picture.
- **What was measured on every unique frame:**
  - the strands' angle, from a structure tensor;
  - the vanishing point;
  - the bars' count and width;
  - hue across the frame;
  - luma.
- **Where the outputs are:** the curves in `3_measurements/nf01_strand_curves.png` (a chart, no reference pixels) and
  the numbers in `strands.json` and `fits.json`.
- **Privacy.** The recording and its frames stay private in `_private_study_media/`. Nothing from them is in this
  pack.

**What the strands do (MEASURED unless marked):**
1. **One hairline** (τ 0–1.1 s). A single thin red line, 0.3 % of the width, centred and full height.
2. **The hairline splits into a fan.** Strands open out of it toward a vanishing point above the frame, from 1 to 45
   strands in about 1.7 s.
3. **The vanishing point crosses the frame** in 1.12 s: it enters at the top, passes the centre, and leaves at the
   lower right.
4. **The strands turn parallel, then roll upright.** The roll fits 90°·(1 − (1 − u)^2.25) over 2.26 s (rms 1.1°): a
   strong ease-out, peaking at about 90°/s.
5. **The wall.** 27–56 bars, 0.5–0.85 % of the width. Colour is sorted across the frame (|Spearman| 0.67–0.84), and
   near-white stays under 1 %. There is no sideways drift: the movement is all the view. It holds about 1.1 s, then
   pushes in over the last 0.6 s.
6. **The wall gathers into the logo's strokes** in about 1.1 s. The outer bars go out first.
7. **The strands live on behind the logo**: dim, soft and drifting at 1.6–5 % of the width per second. The recording
   ends in this hold.

**INFERRED: the five things that make it work.**
- One line becomes many.
- The strands are long and thin.
- The colour is sorted across them.
- The camera, not the strands, does all the moving.
- The strands become the logo's strokes, then stay alive behind it.

## Watch first
- `review/review.mp4`: normal speed, 24 fps, 15 s.
- `review/review_x3_view.mp4`: the same at 960 px wide, for a small screen.
- `review/compare.mp4`: v04 | v05 side by side.
- `sheets/strand_act_keys.png`: 16 frames of the strand act (f104–199).
- `diag/v05_vs_nf01.png`: v05's strand angle, lit share and luma against NF_01's, on the same seconds-since-the-hairline
  axis, both measured with the same script. This is a chart; it contains no reference pixels.

## 2. What v05 changes
- **V8–V12, as designed after v04 (`V05_DESIGN.md`):**
  - V8-a: the faces stay whole until the crossing, and the cut clears as an iris.
  - V9: a faster type build and a longer exit with a last spark.
  - V10: the lone gold bar.
  - V11: the glint starts below the block's top edge.
  - V12: deeper reds.
- **V13, the strand act (new, from your study request; `V05_DESIGN.md` §V13).** The bar field is replaced by one
  bundle of 351 long, thin strands, which does NF_01's beats 1–6 in MICAF's palette and at the Bridge's angle:
  1. a hairline;
  2. a fan through the window;
  3. a burst whose vanishing point crosses the frame;
  4. parallel strands rolling with NF_01's measured ease-out;
  5. a sorted wall pushed in;
  6. a gather down to one gold strand, then the cut on it.
- **What made room for it.** The cut moves 18 frames later (f181 → f199). Camera B still lands at f250, so its
  pull-back is 2.1 s instead of 2.9 s.
- **Beat 7, the living hold, is not built** (D-28).

## 3. Measured (all MEASURED; recorded in `gates.json` with `gate.py record-qc`)

### 3.1 The strand act against NF_01: 5 of 5 proving checks pass (`qc/plan_qc.md`)
| | NF_01 (same method) | v05 | Check |
|---|---|---|---|
| Vanishing point inside the picture | 1.12 s | **0.62 s** (f149–163). Measured vs planned VP: median 3.6 px, max 14.5 px | PLAN-STRAND-VP 15 f ≥ 10 ✔ |
| The roll | 90° in 2.26 s, p 2.25, rms 1.1°; peak ≈ 90°/s | **53.7° in 1.0 s**, p 2.25. Measured vs plan rms **0.63°**; peak 102°/s, last 0.25 s 2.3°/s | PLAN-STRAND-TURN 0.63° ≤ 3 ✔ |
| Colour sorted across the wall (\|Spearman\| hue vs position) | 0.67–0.84 | **0.89–0.90** (f180–188). The first render measured 0.34; see §6 | PLAN-STRAND-ORDER 0.894 ≥ 0.6 ✔ |
| Strands run edge to edge (share of lit px in shapes touching two borders) | 0.93–0.998 | **0.976–1.000** | PLAN-STRAND-CONT 1.0 ≥ 0.85 ✔ |
| Near-white share of lit px | ≤ 0.008 (wall) | **≤ 0.009** (f146–198) | PLAN-STRAND-WHITE 0.009 ≤ 0.03 ✔ |
| Wall brightness: mean luma / lit share | 37.5–85 / 0.30–0.75 | up to **76** / up to **0.66** | — |
| Length of beats 1–6 | 9.4 s | **3.96 s (0.42×)** | — (D-27) |

**How the checks were settled.** Three of these checks changed definition after the first run on v05, each before
any result was reported:
- **CONT.** The first version (peak columns) gave 1.00, too lenient. The second was NF_01's lit share of lit columns
  after turning the frame upright. It reads **0.58 on synthetic, perfectly continuous 1–2 px lines at 54°**
  (VERIFIED), so it measures the rotation, not the strands. The third, used above, counts shapes that touch two
  borders. It is calibrated at 1.00 on continuous lines and 0.03 on dashed ones, at 54° and at 90°, and run on
  NF_01's wall for the comparison.
- **WHITE.** It now uses NF_01's own definition, the share of lit pixels with saturation < 0.25 and max > 200.
- **VP.** The window now starts at the crossing (f146). Before it, the mark's faces fill the frame (lit share
  0.68–0.78) and their edges, not the strands, set the measured vanishing point. The first window from f140 counted
  six such frames.

### 3.2 V8–V12's proving checks, v04 → v05 (the same check run on both)
| | v04 | v05 | |
|---|---|---|---|
| PLAN-WINDOW-TEXTURE: spread in the cut ÷ on the faces, f128–144 (≥ 2) | 0.82 | **1.75** (1.75–2.30) | FAIL, much improved |
| PLAN-CUT-GREY-A: frames with a grey interior (≤ 1) | 3 (luma 88–191, the grey wash) | **9** (luma 63–69) | FAIL. A different thing: the rims' bloom, VERIFIED (§6) |
| PLAN-EXIT-EVENTS: shortest exit event (≥ 4 f) | 3 | **4** | pass |
| PLAN-EXIT-SPARK: frames with the last spark ≥ 6 px at ≥ 200 (≥ 2) | 0 | **0** | FAIL. Cause VERIFIED (§6) |
| PLAN-LONE-BAR: frames with one bar or strand before the cut (≥ 4) | 1 | **4** | pass |
| PLAN-GLINT-SPILL: px changed outside the block (≤ 30) | 742 | **406** | FAIL, 45 % less. The rest is bloom (§6) |
| PLAN-BAR-RED-SAT: red saturation (≥ 0.8) | 0.729 | **0.824** | pass |

### 3.3 The other plan checks: 35 of 45 pass
**Better than v04:**
- white share 0.073 → 0.032;
- BAR-GREY 0.028 → 0.003;
- camera B at 12 frames after the cut 0.114 → 0.178;
- FACE-SAT fails 6 → 3 frames (f44–46, the same frames and values as v04, which v04's diagnostic showed to be the white cut being counted).

**Unchanged:** CUT-LEAD 0, NOTCH-CENTROID 0.00018, JOIN-LUMA 0.13, JOIN-MATCH 0.971, READABLE 2.33 s, HOLD 2.20 s.

**Failing besides the V checks:**
- **ENTRY-STEP 16.6 (≤ 8).** A one-frame drop in mean luma at the crossing, f145 → f146 (56 → 39). v04 had a rise of
  8.6. The faces and rims leave the frame in one frame.
- **SPECTRUM-COVER 0.422 (≥ 0.5).** Lit share in the burst, f148–158, is 0.38–0.45. v04's bars measured 0.558;
  NF_01's burst rises 0.42 → 0.70.
- **KEY-CAM 0.955 (≥ 0.97).** Camera B has 4.5 % of its pull-back left when the keystone's sweep starts (f240).
  This is a side effect of V13: the cut moved 18 frames later and the landing did not.
- **BAR-ONEBYONE 119.** The strands do not go out one by one: the gather takes the wall down to one strand in
  6 frames, and the push splits merged strands (component counts rise 66 → 138 before they fall). NF_01's gather
  is not one by one either (lit share 0.70 → 0.35 in 0.15 s). The rule was written for the bars, so changing it is
  a QC question for you (D-16).
- **EXIT-ONE 2 (≤ 1).** At f344 there is a 1-px fragment beside the closing cut.

**Windows changed.** With the strands, the bar-era checks follow the act (`plan_qc.py`, disclosed in its header):
- BAR-GREY f148–197;
- ONEBYONE f189–198;
- LONE-BAR f188–198;
- BAR-RED-SAT f180–189;
- CUT-GREY-A f98–112 (the iris);
- CAMB-START 12 f after the cut.

PLAN-BARS-BEHIND did not run, because there are no bars. The depth clip that replaces it is shown working in the
frames: no strand shows outside the window before f146.

### 3.4 Other QC
| | v04 | v05 |
|---|---|---|
| Camera A / cut / beams | PASS / PASS / PASS | PASS / PASS / PASS |
| Camera B | ease-start FAIL (V5's moving start; D-16) | the same, 0.30 |
| Video motion | PASS; warns pan speed 48.9 %W/s, kick f186 | PASS; warns **pan speed 457 %W/s** (the burst and roll), kick f166–167 (the yaw turn 16° → 55° over f162–168) |
| Media, beat windows | FAIL: black | FAIL: black 14.04–14.96 s (the exit's near-black hairline frames from f338, as in v04); freeze 11.38–11.88 s (the lock-up hold starts 4 f before the window I set from the plan, f277) |
| Flash proxy (not certified) | peak 0.30 at f144 | peak **0.19** at f184. At most 3 transitions in any second (a flash is 2; the guideline is 3 flashes). The same script gives v04 2; the v04 report's 0 came from an earlier version of the script |
| Render cost (Cycles CPU, 4 samples, 320×180) | 0.76 s/f | shot A 0.72 s/f, **strand frames 3.9 s/f (max 6.1)**, shot B 0.77 s/f; 582 s of rendering. |

## 4. What I saw (OBSERVED on the sheets, with measurements where I made them)
- **The fan in the window works** (f116–140). Thin red and orange strands appear inside the V and multiply, with the
  faces whole around them.
- **The burst reads as NF_01's** (f146–162). The vanishing point enters at the top (f150), sits at the centre (f155:
  the tunnel frame) and leaves at the lower right (f160–163). Red is on the left and pale gold on the right.
- **Parallel and rolling** (f166–190). The strands are horizontal at f172, with red at the top through gold at the
  bottom, then roll to the Bridge's slant. After the fix the colour runs in one direction across the wall.
- **The gather is fast.** Lit share falls from 0.43 (f188) to 0.36 (f190) and 0.02 (f196): about 0.25 s. NF_01 takes about 1.1 s.
- **The lone gold strand** (f195–198) sits exactly where shot B's Bridge begins (join match 0.971).
- **NF_01's beat 1 does not read.** No single hairline is visible before f116 (red minus green ≤ 10 at its planned column, x ≈ 159,
  f104–112). The hairline object is on from f104 (visible, fade-in done by f107, projected at x 158.7 in the saved scene). INFERRED: it runs down the V's axis, where
  the open notch is about 12 px tall at this distance and the white rims cover most of it.
- **The pale gold strands read grey-tan near the vanishing point** (f150–158), as in the sparse proof.

## 5. Critic notes, checked against measurements
Two zero-context critics read only `review/CRITIC_BRIEF.md` and the strips (`review/critic_1.md`, `critic_2.md`;
recorded with `gate.py record-critic` as notes, not a gate). Each claim below was then measured on the delivered
frames or in the saved scenes. Their notes are evidence; they approve nothing.

**Both critics' main problem: the cut never reads as a dark window (f104–144).**
- **CONFIRMED by measurement.** Inside the cut, the share of dark pixels (luma < 20) is **0.00** on every frame
  f104–144; median luma is 98–123, and 17–30 % of the pixels are near white.
- **Their inferred cause is CONTRADICTED.** Both guessed the faces' colour shows through the cut. With the compositor
  off, the same frames are 66–67 % dark inside the cut. **VERIFIED cause: the rims' Fog Glow floods the window**
  (§6.5).
- **Tested fix (one frame each, scene copy in the scratchpad, nothing in the project changed):**

  | Rim strength | f110 dark share | f120 dark share | Near-white px in frame | Spread ratio in ÷ faces |
  |---|---|---|---|---|
  | 4.0 (v05) | 0.00 | 0.00 | 689–808 | 3.0–3.3 |
  | 1.5 | 0.36 | 0.40 | 503–604 | 3.0–3.3 |
  | 1.0 | 0.69 | 0.51 | 433–510 | 3.0–3.3 |

  The strands stay visible at every strength (the spread ratio does not change). This is V20 (§7).

**Their other claims:**
| Claim (critic) | Verdict | Measurement |
|---|---|---|
| No single gold strand is left before the cut; the last strand is steeper than the wall (2) | **CONTRADICTED** in part | PLAN-LONE-BAR finds exactly one strand on f195–198. Its angle is 53–54° on f190–199, the wall's angle |
| The last strand is a different object: a tapered blade that does not move for 5 frames (2) | **CONFIRMED** | It is the tapered LastBar, static f195–199. V21 |
| The strands leave by a diagonal wipe, not one by one (1, 2) | **CONFIRMED** | By design ("farthest from the gold strand first"); it reads as an area wipe. Lit share 0.43 → 0.02 in 0.25 s (D-27) |
| The roll starts from a stall (1) | **PARTLY** | About 6 frames near horizontal (f164–171) while the yaw completes. The roll itself starts fast: 4° (f172), 13° (f174), 21° (f176). NF_01 also has a 0.37 s gap between the burst and the roll |
| No visible push or widening on the wall, f181–189 (1) | **PLAUSIBLE** | By plan the push is only 35 % done at f189; most of it falls in the gather |
| Camera B holds, then kicks (1) | **CONTRADICTED** | Camera distance grows smoothly 1.681 → 2.972 m over f199–220; the largest step is 0.098 m (f223). The keystone's width shrinks steadily: 161 px (f203) → 100 (f221) → 74 (f241) |
| The lower glint is missing (2) | **CONTRADICTED** | Pixels changed on f310–316: 52–288. It is brief |
| The glint spills above the block (1, 2) | **CONFIRMED** | Bloom, VERIFIED (§6.4) |
| The exit is compressed; no final spark (1, 2) | **CONFIRMED** | PLAN-EXIT-SPARK 0; cause VERIFIED (§6.2) |
| A green halo on f346–347 (1) | **CONFIRMED** | RGB about (33, 40, 28) beside the closing cut. Cause not established |
| A pink cast at f19 (1) | weakly | RGB about (48, 41, 40) |
| The pale gold reads grey-beige (1, 2) | **CONFIRMED** | V19 |
| The beams read as spray and the pieces are frayed, f210–235 (1, 2) | OBSERVED by both | Not measured this round |
| The cut widens and the lower cut strikes in about 2 frames, f25–29 (1, 2) | OBSERVED by both | This is the tear's timing, still your decision (D-20) |
| The push barely shows, f73–102 (1, 2) | OBSERVED by both | The first act's timing, still your decision (D-23) |
| The red MICAF lettering has low contrast (2) | OBSERVED | Polish, for look-dev |

## 6. Causes found in this round (each VERIFIED by a test)
1. **The wall's colours were not sorted** (ORDER 0.34 in the first full render).
   - **Cause.** The colours were ranked at f196, after the push. The push reorders strands of different depths on
     screen, and only 54 of the 117–129 wall strands on screen at f180–188 were ranked. The rest fell back to a
     symmetric order and came out mostly crimson.
   - **Test.** A plain-Python replica of the strand builder, with the same seed and draws, reproduced the 54. It gave
     bucket-against-position Spearman −0.14…−0.26 as built, and −0.88…−0.91 when ranked at f184.
   - **Fix.** Every wall strand is now ranked at f184, crimson on the left. Re-rendered f100–198: **0.89**. The wall
     before the fix: `diag/order_before_fix.png`.
2. **The end spark does not flare** (V9).
   - **Cause.** The opening flare at f20 never came from the 9 mm spark sphere. In linear light the brightest pixel
     there (48.8) lies 18 px from the sphere and stays when the hairline is hidden. Which object makes it is not yet
     established.
   - **Test.** At f350 the sphere is 0.86 px across and peaks at 0.60 linear, below the glare threshold (1.02); with
     the denoiser off it still shows no glare (2 px ≥ 200). Scaled 3× (2.6 px) it peaks at 33.7, with 12 px over the threshold; scaled 6×, 33 px over.
   - **Rejected first guess.** "The spark is smaller in shot B" was CONTRADICTED: both cameras are 4.67 m from the
     mark.
3. **The grey in the cut, f104–112 (CUT-GREY-A).** This is the rims' Fog Glow over a window that is now black. With
   the compositor off, the grey pixels drop from 717 to 58 (f106) and from 759 to 48 (f110). In V8-a's design the
   window opened onto the bars; V13 opens it 18 frames earlier onto darkness.
4. **The glint's spill** (V11). The change above the block rises smoothly from 19 to 57 levels over the 14 rows up to
   the edge (f290). That is bloom, which moving the streak's start down the edge cannot remove.
5. **The cut does not read as a dark window, f104–144** (both critics' main problem).
   - **Cause.** The rims (RimU, RimL, emission strength 4.0) feed the Fog Glow (threshold 1.02, size 7), and the glow
     fills the open notch, which is only about 12 px tall at this distance.
   - **Test.** Compositor off: 66–67 % of the cut is dark, against 0.00 delivered. Rims at 1.0 with the compositor on:
     0.69 (f110) and 0.51 (f120). This also explains most of CUT-GREY-A (item 3).

## 7. Proposals for v06 (only if you ask for them)
| | Problem | Proposal | Proving check |
|---|---|---|---|
| **V20 (first)** | The rims' glare floods the window, so the cut never reads dark (both critics' main problem; VERIFIED §6.5) | Rim strength 1.0–1.5 in shot A while the window is open (f101–146), or keep 4.0 and mask the glare out of the notch. Tested on one frame: dark share 0.51–0.69 at 1.0, 0.36–0.40 at 1.5, against 0.00 | a new **PLAN-WINDOW-DARK**: dark share (luma < 20) inside the cut, f108–140, median ≥ 0.4; PLAN-WINDOW-TEXTURE and CUT-GREY-A stay |
| V21 | The last strand reads as a different object: tapered, and static for 5 frames | Make it the same thin, untapered strand as the wall, and keep the push moving through f195–199 | PLAN-LONE-BAR stays; strand width f190–199 within 1.5× the wall's median |
| V14 | The end spark is 0.86 px and never glares | The exit spark at 3× radius (27 mm ≈ 2.6 px), keyed only for f348–353; the opening is unchanged. Tested on one frame: 12 px over the glare threshold | PLAN-EXIT-SPARK |
| V15 | The glint's bloom spills above the block | Either (a) start the glint at least 15 cm below the top edge, or (b) lower its strength so its bloom stays inside the block. Each choice is checked against GLINT-SEEN ≥ 12 f | PLAN-GLINT-SPILL, -SEEN |
| V16 | Luma drops 16.6 in one frame at the crossing | Fade the faces and rims out over f142–146 instead of losing them in one frame | PLAN-ENTRY-STEP |
| V17 | The keystone starts before camera B settles (0.955) | Move the keystone sweep 3 f later (and the cut's light with it), or land camera B 3 f earlier | PLAN-KEY-CAM, CUT-ORDER |
| V18 | The single hairline (beat 1) is not seen | Start the hairline off the V's axis, inside the wider part of the notch, or give it 2× width for f104–116 | a new check: one red line visible inside the window, f104–115 |
| V19 | The pale gold strands near the VP read grey-tan | Deeper gold for the far strands (bucket 7 toward amber) | hue/saturation of the far strands, f150–158 |

## 8. Decisions for you
- **D-27: more time for the strand act?** It is 0.42× NF_01's length. The gather is 0.25 s against about 1.1 s, and
  the wall barely holds. The options:
  - a longer runtime (this is D-25 too);
  - a shorter first act (D-23);
  - keep 15 s as it is.
- **D-28: build beat 7, strands alive behind the mark in the hold?** Shot B's black matte would have to go, so that
  dim, slow strands can show behind the mark. This is a look decision.
- **D-29: revise into v06 with V14–V21, and which of them?** My recommendation is V20 first: both critics named the
  window as the main problem, and its cause is verified.
- **D-16 now also covers:**
  - BAR-ONEBYONE under the strands (a fast gather is the reference's);
  - CUT-GREY-A for bloom, as opposed to a grey plane.
- **Still open:** D-25, D-17, D-20, D-22, D-23, D-1, D-4, D-5, D-6, D-8, D-11.
- **D-12: toggleops.** Connect it if you want it used.

## 9. Lessons added (`lessons/entries/`)
- `2026-12-01-blender-shape-key-add-copies-the-current-mix-unless-from-mix.md` (VERIFIED)
- `2026-12-01-many-additive-emissive-strands-clip-to-white-where-they-over.md` (VERIFIED)
- `2026-12-01-rotate-then-count-columns-continuity-fails-on-thin-slanted-l.md` (VERIFIED)
- `2026-12-01-sort-colours-by-screen-position-at-the-frame-the-audience-re.md` (VERIFIED)
- `2026-12-01-glare-from-bright-edge-rims-fills-a-small-dark-window-measur.md` (VERIFIED)
