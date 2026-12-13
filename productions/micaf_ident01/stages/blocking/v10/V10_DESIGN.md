# MICAF ident 01, blocking v10: the M becomes its strands (V36, "the comb")

**Status (3 Dec 2026): a design for a blocking revision, at 320×180. Nothing is approved.** Render 4 is the delivered
v10; renders 1–3 are kept in `render1/`–`render3/` (changes at the end of this note).

## The Director's words
The Director attached v09's frame f103 (the M with the white cut, just before the strands burst forth) and wrote:
**"let's do one more round of iteration before the sound . at this point of the video where the strands are about to
burst forth, this is how i want it. i want the 'M" or this image attached to seamlessly transition into the strands of
evenly spaced vertical or diagonal strands of colored lights wihch also seamlessly transitions into the next frames.
let the transitions be smooth, seamless and beautiful to the eye of the viewer. you are at liberty to make one more
reference to our reference. you the toggleops mcp and all skills and superpowers you may need to come up with a more
elegant and professionally delivered animated ident. consider this to be our last iteration if the outcome is clean
and professional comparable to the hollywood standard that we envision."**

This is a go-ahead to revise. It approves no stage.

## How I read it (INTERPRETATION, stated so the Director can correct it)
- **"This is how i want it"**: f1–103 stay exactly as v09 (MEASURED: v10's f103 against v09's, largest difference 4
  code values, 3 px above 2). Shot B (f199–360) is not rebuilt.
- **"Seamlessly transition into ... evenly spaced vertical or diagonal strands"**: the M itself turns into evenly
  spaced strands. Nothing is added on top of it and it does not cut away.
- **Diagonal, not vertical.** I chose the angle of the M's own keystone, 54.97° on screen. It is the angle of the
  Bridge's slashes and of the lone strand that shot B opens on. The strands therefore need no turn or roll to meet the
  next shot. Vertical would need a 35° roll before the cut, which is the kind of extra move the Director called
  unclean in v09. If the Director wants vertical, it is one plan value plus a roll, and it is their call.
- **"Which also seamlessly transitions into the next frames"**: the strands carry on to the cut. The wall gathers to
  one gold strand, and that strand is shot B's first line.
  - This overlaps V32 ("the gold strand to the cut"), which the Director answered "Not now" on 2 Dec. I built it
    because this request asks for the strands to lead seamlessly into the next frames. If that is not what they
    meant, the gather can end on any strand.
- **What is dropped:** v09's radial burst, the tunnel, the vanishing point's crossing, the turn and the roll
  (STRAND_ON False). The critics' points D-35–D-38 were about those elements, so they do not apply to v10. They stay
  the Director's to close for v09.
- **"The last iteration" does not start sound, the motion stage (480×270 with blur) or a final render.** Those wait
  for the Director's own words. I do not call this Hollywood, approved or final. Only the Director can say that.

## Things I must say plainly
- **No "toggleops" tool exists in this session** (as at v05, D-12). I could not use it.
- **"All skills and superpowers" does not authorise paid generation.** Nothing was generated with Kling, Seedance,
  Higgsfield or any other paid service. Every pixel is Blender, built by script.
- **The reference.** "One more reference to our reference": I re-read NF_01's verified principles
  (`KNOWLEDGE_BASE/.../NF_01_netflix_ident/4_verified_principles/ANALYSIS.md`). I used its grammar only, never its
  images or its mark:
  - **one line becomes many:** the gold strand lights first, then the rest;
  - **long, thin strands, edge to edge;**
  - **colour sorted across the bundle;**
  - **the movement is the camera:** nothing slides sideways in the wall;
  - **the wall narrows to the logo:** here the wall narrows to the one strand that becomes the Bridge.

  The private study media were not opened for this round and are not in any deliverable.

## V36, beat by beat (micaf_plan v10 block; blocking_a `comb_material`, `comb_meshes`)
All frames at 24 fps; frame n starts at (n − 1)/24 s.

| Frames (s) | What happens | How it is built |
|---|---|---|
| f1–103 (0–4.25 s) | v09, unchanged | same script path; camera A keeps v09's track to f103 |
| f104 (4.29 s) | **The swap.** The M is now drawn by the comb, invisibly | CombFace is a copy of the M's own solid (its walls and back face, ray-aligned) with the M's own surface (albedo 0, specular 0.35, roughness 0.38). The swap test under the blocking preset: f104 against f104 rendered with the M kept differs by at most 1 code value, 0 px above 2 (VERIFIED, `diag/swap_one_r0` vs `diag/p4`). It is re-run on the final settings as PLAN-COMB-SWAP (`diag/swap_one`). |
| f103–111 (render 3) | **The cut clears from its centre outward**, more slowly than v09 after f103 | `IRIS_A_V10` (103, 111, 0.14): a cubic Hermite from f103's value (0.259) to 1 at f111, monotone; the interior's strength (CUT_U/CUT_L 1.5) holds until f110. f≤103 are unchanged. Render 2: the iris finished at f107 and the glow collapsed over f104–105 |
| f104–110 (4.3–4.6 s) | **One line first.** The gold strand narrows out of the M's face along the Bridge's centre line and runs out to the frame's edges (by about f110) | a clock (smoothstep, 0 → 2.35 m over f104–140) passes each band at its distance from the gold line; the gold band leads the rest by 0.08 m of the clock |
| f107–115 (render 4) | The cut's white rims take on the M's colours, then hand their light to the gold strand | RIM_TINT_A mixes the rims' emission from white to the brand ramp of world x over f107–110 (render 2: f106–110); RIM_A holds them to f109 and fades them by f115 (render 2: f108–114) |
| f110–118 (4.6–4.9 s) | **The striped M.** Band by band, from the gold strand outward, the M's face narrows into evenly spaced strands. Its cuts stay as gaps, so for a moment the M is drawn in stripes | face mode: each band's half-width goes from more than half the spacing (solid) to the strand's width, and its strength goes from the face's level to the strand's |
| f116–130 (render 3) | **The unfold.** The strands grow along their length past the M's outline until they fill the frame | outer mode: a strand shows from its nearest point to the M's bounding box outward, 0.40 m of the clock after its band (render 2: 0.58, which left f116–118 still), growing at 1/0.35 of the clock's rate (the gold one 2× faster) |
| f124–150 | The brand gradient widens across the wall | the colour is the brand ramp of world x, widened by ×(1/0.4), deepening toward crimson #8E0F1A on the far left |
| f130–176 (5.4–7.3 s) | **The wall.** Even 55° strands, red on the left, orange on the right, the gold one between them. The camera's push slows. Faint pulses travel along the strands (f134–172) | spacing 0.0621 m: 7.96 px at f130, 10.89 px at f198. Strands 1.5 px, the gold one 2.0 px. Pulses only dim a strand, from 1 down to 0.65, never above the brand level. |
| f176–194 (7.3–8.1 s) | **The gather.** The strands go out from the outside in, both sides alike on screen, faster at first | strands with index above G go out, G = 30·(1 − u)^1.8 over f176–194, soft over 1.2 strands; render 3 scales G per side by its reach to the frame's edge (`COMB_GATHER_SIDE` 1.0 left / 0.83 right: the frame reaches 199 px left and 165 px right of the gold strand) |
| f188–198 | **The swell.** The lone gold strand brightens into the cut | the gold strength rises ×1 → ×2.2 (1.3 → 2.86) |
| f198 \| f199 (8.25 s) | **The cut** to shot B's first frame, unchanged | camera A's last distance is solved so the gold strand lands on shot B's line |

### Camera A (cam_a_lambda_v10)
- It keeps v09's path and speed to f103 (0.547 m/s), then follows one quartic speed profile:
  - peak 0.71 m/s at f119;
  - a monotone fall to 0.144 m/s at f198 (no dip and rise, which a cubic gave: 0.105 m/s at f190, then 0.184).
- The camera stays on the line from the opening camera to the notch's centroid, so the notch stays the focus of
  expansion.
- Its last distance (2.538 m, λ 0.54334) is solved from shot B's first frame, so the gold strand's offset matches shot
  B's line (−18.08 px, from the plan).
- Camera A lands 2.54 m from the face, much farther than v09 (which flew through the mark). The wall's strands
  therefore stay thin and even instead of rushing past.

### Rendering
- **The strand act f104–198 renders at 64 samples without the denoiser** (`COMB_CLEAN`). f1–103 and shot B keep the
  blocking preset (4 samples + OpenImageDenoise).
- **Why (VERIFIED, `diag/nodenoise`).** At 4 samples the denoiser overshoots 1.5-px red strands to R 255 in 13 % (f150)
  and 31 % (f180) of the left third's lit px. At 64 samples without it: 0 %, with strand peaks at R 212–214.
- **The cost.** About 6 s a frame instead of 1 s.
- **A disclosed side effect at f104** (MEASURED, `diag/p6` vs `diag/p4`). The switch makes edges crisper: 802 px change
  by more than 10 code values. f103 → f104 already changes 2,066 px by more than 10, because the cut's glare is
  collapsing. The critics are asked about f103/f104.

## Proving checks (written before the v10 render; `v10_checks` in `scripts/plan_qc.py`)
They ran on v09 first, with v10's plan, so each check's v09 value shows what v09's frames do against the same lines
(`v09/qc/plan_qc_v10checks.md`). All limits are PROPOSALS.

| Check | What it measures | v09 | Rule |
|---|---|---|---|
| PLAN-COMB-SWAP | px of f104 more than 2 code values from f104 rendered with the M kept | not run (v09 has no swap) | ≤ 20 |
| PLAN-COMB-ANGLE | structure-tensor angle on the wall f130–176, minus 54.97° | 123.9° (v09's wall is upright, then turns) | ≤ 0.5° |
| PLAN-COMB-EVEN | coefficient of variation of the spacing between strands f130–176 | 1.03 | ≤ 0.08 |
| PLAN-COMB-ONLINE | share of lit px on a planned strand, f126–190 | 0.039 | ≥ 0.97 |
| PLAN-COMB-SEAM | share of lit px off every strand within 2 px of the M's outline (narrowed bands only), f116–134 | 0.57 | ≤ 0.03 |
| PLAN-GOLD-TRACE | share of gold px on the gold strand, f110–198, and gold on every frame | 0.0; no gold f166, 188, 190 | ≥ 0.95, none missing |
| PLAN-CUT-MATCH | the lone line's offset and angle across the cut | 0.13 (0.07 px, 0.13°) | ≤ 0.5 |
| PLAN-CUT-LOOK | largest channel difference of its core colour across the cut | 66 (core B 157 → 223) | ≤ 30 |
| PLAN-GATHER-ORDER | strands go out outside-in, both sides within 1 | 13 | 0 |
| PLAN-COMB-CLIP | share of lit px with R ≥ 254 and G < 100 (red past its brand level) | 0.388 | ≤ 0.02 |
| PLAN-CAM-FLOW | frames after camera A's peak speed where it speeds up again | 0 | 0 |

The checks that measured v09's tunnel and burst (STRAND-*, EMANATE-*, BURST-*, FLOW, ROLL-CONT, VP-MONO and the
others) do not apply to v10, and the report lists them as not run, with the reason. The bar-era windows follow the comb
instead:
- CUT-LEAD ends at f107;
- BAR-GREY, LONE-BAR and BAR-RED-SAT use the comb's frames;
- BAR-ONEBYONE is not run (the comb's strands go out in pairs, one on each side, by design; GATHER-ORDER measures the
  gather);
- WINDOW-TEXTURE is not run (by f128 there is no window left).

## Proofs before the full render (`diag/`)
- **p1** (f103–198 subset). Corrections from it:
  - solid chips were left at the M's corners while strands already ran to the frame's edges, so the unfold now waits
    0.58 m of the clock (`COMB_OUT0`);
  - grey rims lay over the strands at f112–114, so they now fade over f108–114;
  - a 0.24 % sliver was in neither mesh, so the ring's hole is now the M's outline.
- **p2.** Measured:
  - face + cuts + ring = outer within 1.6×10⁻⁷ m² of 24 m²;
  - f103 = v09 within 4 code values.

  The swap and the clipping were found here.
- **swap_one_r0 / p3 / p4.** The swap: the flat face lost the M's wall slivers (189 px above 10). The solid copy cut that
  to 74; with the M's own surface it fell to 0 above 2.
- **p5 / nodenoise.** The clipping:
  - pulses of 1 ± 0.25 pushed red strands above their brand level, so the pulses now only dim;
  - the remaining clipping was the denoiser's overshoot (above).
- **p6.** The cut:
  - with the swell (×2.2), f198's line core is 255/255/218 against shot B's 255/255/223;
  - offset 17.36 against 17.33 px; angle 54.95° against 54.83°;
  - a width swell (×1.1) made f198 wider than f199, so it was dropped.
- **Render 1 → p7 → render 2 (the rims).** Looking at render 1's every-frame strip, the cut's white rims read as grey
  bars over the opening face at f111–113 (OBSERVED). White emission at half strength over black is grey. The rims now
  turn to the brand ramp of world x over f106–110, before they fade (`RIM_TINT_A`).
  - MEASURED (`diag/p7` vs `render1/frames`): near-neutral px (saturation < 0.25, luma 40–200) in the M's region go
    from 63/68/106/298/378/316 at f108–113 to 0 on every frame f108–116.
  - f104 and f106 are identical to render 1 (max 0).
  - Render 1 is kept in `render1/` with its own QC and review pack. Render 2 is the delivered v10.
- **Render 2 → p8 → render 3 (the critics' rhythm and the gather).** Two zero-context critics read render 2
  (`render2/review/critic_1.md`, `critic_2.md`; checked in `render2/review/critic_checks.md`). Both ranked the
  transformation's stop-start rhythm first. MEASURED (mean change a frame inside the mark's box): 8.7 at f104, 2.0–2.6
  at f106–107, 4.5–5.0 at f117–118, then a rise. Both also saw the gather empty the upper left first. Three changes:
  - the cut's iris continues more slowly after f103 (above): the halo above the mark goes 86.6 → 80.2 → 58.1 → 44.9 →
    40.1 over f103–107 (render 2: 86.6 → 62.3 → 39.0 → 36.3);
  - the unfold starts as the last bands narrow (`COMB_OUT0` 0.40): f117–118 change 8.8 / 7.1 (render 2: 5.0 / 4.5);
  - the gather is timed per side: each side's farthest lit strand as a share of its reach is 0.74/0.71, 0.53/0.52 and
    0.32/0.33 at f182–186 (render 2: 0.74/0.90, 0.53/0.65, 0.32/0.39).
  - Proof `diag/p8` rendered every frame f100–128 and f176–194; f100–103 match render 2 (max 1).
  - PLAN-GATHER-ORDER was AMENDED after the critics: it compares the sides as shares of their reach. Its detail had
    labelled the screen's sides the other way round (my error), now corrected.
- **Render 3 → p9 → render 4 (the rims' half-tint).** Render 3 tinted the rims over f108–112 and held them to f111.
  Its QC failed PLAN-GOLD-TRACE at f110 (0.582: 644 gold-coloured px, 373 of them on the gold strand). OBSERVED at full
  size: the rims, half-way from white to orange, were a pale peach beside the gold strand as it reached the frame's
  edges. The rims now tint over f107–110, once most of the interior has cleared (iris 0.77 at f107), and fade over
  f109–115. Proof `diag/p9` (f104–118, every frame): 373 gold px at f110, all on the strand; mark-box change 3.1–5.8 over
  f104–111. Render 3 had no critics; its QC is in `render3/qc/` and recorded in `gates.json`.
- **Render 4 → render 5 (the transformation slowed).** Two zero-context critics read render 4 (`render4/review/
  critic_1.md`, `critic_2.md`). Both ranked first that f102–117 goes by too fast to read. MEASURED (`render4/review/
  critic_checks.md`):
  - the cut's white goes 440 → 121 px over f103–105;
  - the gold strand goes 17 → 266 gold px in one frame (f107–108) and is edge to edge by f110;
  - the face's gaps open over the whole face in 4 frames (f113–116), with no order by distance from the gold strand;
  - the striped M lasts 2 frames (f115–116).
  - The reference grammar (NF_01) holds one hairline alone for 1.13 s, then goes from 1 to 45 strands over 1.7 s.

  Render 5 keeps every clock-metre threshold of render 4 (lead, thin, grow0, out0, growth rates); only the clock's pace changes (`COMB_CLOCK_KEYS`, PCHIP):

  | Frames | Clock | What happens |
  |---|---|---|
  | f104–116 | 0 → 0.173 m | the gold band narrows and the gold strand runs to the frame's edges (render 4: f104–110) |
  | f116–142 | to 0.85 m | the face narrows band by band, outward from the gold strand, about one band every 2.5 frames (render 4: f110–119) |
  | from f134 | ≥ 0.602 m | the strands begin to grow past the outline (render 4: f116) |
  | f160 | 2.35 m | the wall is complete (render 4: f134) |

  The rest of the retime:
  - The clock's highest rate is 0.115 m per frame at f150 (render 4: 0.098 at f122).
  - The cut's clear is lengthened to f115 (`IRIS_A_V10` (103, 115, 0.11); f ≤ 103 unchanged), and the interior keys move with it.
  - The rims are tinted by f110 (render 4's timing) and fade over f110–116, before the gold strand spans the frame at f116.
    Render 5's first run held them to f112 and faded them over f112–118. They showed as bright red slivers beside the gold
    strand at f112–115, and failed PLAN-COMB-SEAM at f116 (0.153: 13 of 85 lit px near the outline off every strand).
    PLAN-COMB-CLIP read 0.017 at f112. That run's QC is in `diag/render5a_qc/`.
  - The pulses rise over f140–152 and the gradient widens over f142–166, both after the unfold.
  - Unchanged: f1–103, the camera, the gather (f176–194), the gold strand's swell and the cut, and shot B.
  - The wall then holds complete for f160–176 (render 4: f134–176).

  Three wall checks in `plan_qc.py` were AMENDED before render 5 was rendered:
  - PLAN-COMB-ANGLE and PLAN-COMB-EVEN now start once every face band has narrowed (comb_clock ≥ `COMB_NARROWED` 0.85 m, f142), never before f130.
  - PLAN-COMB-ONLINE likewise, never before f126.
  - Render 4's windows are unchanged by this rule.

  The critics' other findings are decisions for the Director, not changes:
  - **The gold line's drift** (D-44). VERIFIED: it is the push's scale about camera A's aim pixel, which sits 19.1 px from the strand. Its end is fixed by shot B's first frame.
  - **The keystone's front-loaded widening at f200** (the open decision D-17, the join). It is in shot B, which v10 does not change.
- **Render 5's second run: f13–37 re-rendered.** After the full run, f13–37 (the spark and hairline) differed from v09
  by up to 67 code values (2893 px above 2). The first run of render 5 and render 4 had matched within 2.
  - The same frames rendered alone (`diag/rerun_open`, and f16/23–25 in `diag/rerun_f23`) match v09 within 1.
  - The cause was not found, so it is SUSPECTED, not verified: same settings, no stop in the log; the load average rose from 7 to 19 during the run.
  - The re-rendered f13–37 replace the full run's frames, which are kept in `diag/fullrun_f13_37/`. The run's own logs are unchanged.
  - After the swap, f1–102 match v09 within 2 (0 px above 2), and the QC was rerun.
