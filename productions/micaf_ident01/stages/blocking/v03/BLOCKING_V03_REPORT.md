# MICAF ident 01: Direction A "Light in the cut", blocking v03 (back to the Netflix reference)

**Status (30 Nov 2026): nothing is approved.**
- **The Director's words.** "Yes, build v03" (the v02 report's P1–P9). Then: "note that the second is deviating
  from the netflix reference. let v3 return to the reference with much improvements".
- **Not an approval.** Those words are a go-ahead to revise, not an approval of any stage. `gates.json` holds QC and
  critic notes only.
- **What this is.** A 320×180 blocking proof with flat brand colours and no bevels.
- **The design.** `V03_DESIGN.md` maps every Netflix beat to its MICAF form and gives the trademark line kept:
  - no N, no ribbon;
  - no Netflix red;
  - no vertical multicolour bars;
  - no "ta-dum".

**What the evidence says (details in §2–4):**
- **Closer to the reference.** v03 now follows the reference's beats:
  - the mark shreds into its own colours;
  - the camera passes into a wall-to-wall field of slanted bars (lit share 0.554; v02 0.286);
  - the bars thin to one bar;
  - a cut lands on that bar (IoU 0.971, within 0.2 px);
  - beams build the mark, with the keystone last (14 f after the pillars, camera 97.6 % landed) and a seal.
- **Plan checks.** 22 of 23 pass. PLAN-ENTRY-STEP fails at +9.6 per frame; it is a rise, where v02 had a drop of 26.1.
- **The main problem, VERIFIED.** Both critics independently found it: the light in the cut stops being light as the
  camera reaches it (f127–145). A diagnostic render reproduced the cause: my P1 fade dims and warms the cut card into
  a flat orange, then brown, triangle. It is a new form of the v02 fault, not a fix for it. V1 in §5 proposes the
  repair.
- **Also VERIFIED:**
  - the bars go grey as they fade, and some read as flat boards;
  - the keystone's order is squeezed into f238–248, with a grey ramp;
  - the glint is too small to see (≤ 22 px);
  - the exit ends on two hairlines and two dots, 17 px above the opening spark, with 3 frames of black.
- **CONTRADICTED:** the claim that the bar changes at the cut.

## Watch first
| File | What |
|---|---|
| `review/compare.mp4` | v02 \| v03 side by side at 24 fps |
| `review/review_x3_view.mp4` | v03 alone, scaled ×3 for viewing (still 320×180 pixels) |
| `review/review.mp4`, `blocking_v03.mp4` | v03 at its true size, with and without the caption band |
| `review/strips/`, `sheets/` | every frame; the sparse-proof sheets with mean luma and white share per frame |

## 1. What v03 changes
| Netflix beat (research §2) | v02 | v03 |
|---|---|---|
| the push accelerates; the strokes shred into streaks | the faces dimmed to 0.3; the light went out at entry | the M shreds into 340 strands of its own colours, all inside its outline (f106–140). The faces dissolve while the strands brighten, and the cut fades instead of being hidden (P1) |
| — | the push aimed at the throat; the notch left the top of the frame | the push aims at the notch's centroid (P2) |
| through the letter: wall-to-wall bars of colour | a radial warp around a dark centre, seen through a matte | the camera crosses the notch into 420 lens-facing bars at the M's angles (44–57°). They are spread over 7 m of depth: crimson near, orange, gold far (P3: the move ends somewhere bright) |
| the bars thin, separate and go out; one bar is left | an orange swish across the lens | each bar goes out on its own frame (f156–178), and one gold bar is left. The camera slows to 0.6 m/s |
| — (join) | a swish that covered the lens | a cut on the last bar. It is built as a scaled copy of shot B's first frame, so it lands on the same pixels |
| theatrical: beams of light converge to form the logo | the pieces settled as objects; the keystone slid in from below | the bar widens into the Bridge made of gold light. 70 red beams rise along the slash angle and build the Red pillar from its lower left; 70 orange beams descend and build the Orange pillar from its upper right. Each pillar's gradient sweeps in just behind its landing beams |
| — (keystone) | the keystone slid in while the camera was still a third from landing; no seal | the keystone is last: its gradient sweeps up the band (f240–247) after the camera has landed 97.6 %, pushes the gold light out of the top, and the cut lights white on the seal (P5, P6) |
| — (strikes) | 24 f apart | 7 f apart (P7) |
| — (exit) | the cut faded | the cut closes back into its hairline, the hairline runs back into T1 and a last spark goes out (P9) |

Unchanged: the timing up to f139, the camera B pull-back, the type, the glint (P8: judge it at the motion stage) and
the hold.

**Fixes found in the sparse proofs (before the full render):**
- The faces were still lit at f144, so the notch's walls showed as flat planes (the v01 defect). They now dissolve by
  f140.
- The Bridge light (#FFF0D6 at 1.8) rendered pure white over 11–14 % of the frame. It is now gold #FFD08A at 1.3.
- A dim warm cut read as a flat beige plane before the pillars existed. The cut now stays dark until the seal.
- A uniform fill read as a dark translucent rectangle. Each piece now fills with a sweep behind its beams.
- Two masks clamped at 0 left a dark seam in the keystone's sweep. They now sum to exactly 1.

## 2. Measured (all MEASURED; recorded in `gates.json` with `gate.py record-qc`)
The render ran on Cycles CPU at 320×180, 4 spp, under `nice -n 19`.
- Shot A: median 0.716 s per frame, 146.8 s.
- Shot B: median 0.356 s per frame, 68.4 s.
- Wall clock: 3 min 45 s for 360 frames.

### Plan checks (`qc/plan_qc.md`): 22 of 23 pass
Every new check was first run on v02 (`../v02/qc/plan_qc_v03checks.md`) to confirm it fails where v02 failed.

| Check | v02 | v03 | Rule | v03 |
|---|---|---|---|---|
| PLAN-ENTRY-STEP (largest mean-luma step, f110–160) | 26.06 (a **drop**, f139→140: 56.5 → 30.5) | **9.63** (a **rise**, f138→139: 80.8 → 90.4) | ≤ 8 (P) | **FAIL** |
| PLAN-SPECTRUM-COVER (lit share, f148–158) | 0.286 | 0.554 (min 0.37, max 0.79) | ≥ 0.5 (P) | PASS |
| PLAN-JOIN-BAR (lit share at f180) | 1.0 (the swish covered the lens) | 0.023 | (0, 0.35] (P) | PASS |
| PLAN-JOIN-MATCH (IoU, f180 vs f181) | 1.0 (trivial: both frames fully covered) | 0.971 | ≥ 0.6 (P) | PASS |
| PLAN-NOTCH-CENTROID (screen drift, f1–146) | 0.7097 W (the notch left the frame) | 0.00018 W | ≤ 0.002 W | PASS |
| PLAN-JOIN-LUMA | 5.24 | 0.14 (4.8 → 4.9) | ≤ 15 | PASS |
| PLAN-JOIN-FLAT (flat colour-card frames) | 2 (f180, f181) | 0 | ≤ 2 | PASS. The near-black one-bar frames f174–182 are listed separately and not counted |
| PLAN-WHITE-SHARE (worst frame) | 0.064 | 0.063 (f131) | ≤ 0.6 | PASS |
| PLAN-TEAR-MAXSTEP | 0.489 | 0.418 | ≤ 0.6 | PASS |
| PLAN-STRIKE-GAP | 24 f | 7 f (HIT 1 f25, HIT 2 f32) | 6–8 f | PASS |
| PLAN-FILL-GAP (keystone last) | — (v02: KEYSTONE-GAP 25) | 14 f (95 % filled: Red f229, Orange f233, Bridge f247) | ≥ 8 | PASS |
| PLAN-KEY-CAM (camera B progress as the keystone starts) | 0.67 at f222 | 0.976 at f240 | ≥ 0.97 | PASS |
| PLAN-SEAL | — (no seal) | 0.0 (keystone light 1.30 at f244 → 0 at f247) | ≤ 0.5 | PASS |
| PLAN-SAFE-B | — | 0 frames out (f220–250) | == 0 | PASS |
| PLAN-SHRED-INSIDE | — | 1.0 (340 strands) | ≥ 0.99 | PASS |
| PLAN-BARS-BEHIND | 0.110 m (blades) | 0.0149 m (nearest bar y 0.0749, back face 0.060) | > 0 | PASS |
| PLAN-READABLE | 63 f (2.62 s) | 60 f (2.50 s, f69–128) | ≥ 31 | PASS |
| PLAN-HOLD | 2.43 s | 2.43 s | ≥ 2.2 | PASS |
| PLAN-NEARCLIP, PIVOT-DRIFT-A/B, BLACK-FIRST/LAST | pass | 0.0977 m; 0 / 0; 0 / 0 | | PASS |

**About the ENTRY-STEP fail (MEASURED).**
- **v03 brightens into the entry.** Mean-luma steps from f133 are +3.8, +3.9, +4.0, +5.1, +6.5, +8.0, **+9.6**, +5.7,
  +3.3, +5.5, +8.3, +5.0, −4.2, +7.1, −2.3, −4.8, −7.5, −8.4. The largest step is a rise inside an accelerating ramp:
  the strands brighten while the camera closes on the notch.
- **There is no drop at the entry.** The largest drop is −8.4, as the field starts to thin after f150. v02 dropped
  by 26.1 in one frame (f139→140).
- **The limit is still a proposal.** It was written to catch v02's drop and does not tell rises from drops. I have not
  changed it. Whether a rise of 9.6 per frame is acceptable is part of D-16 in §6.

### Other QC
| Report | v02 | v03 |
|---|---|---|
| `camera_A`, `camera_B` | PASS | PASS (camera B ease start 0.0011, end 0.0) |
| `cut` | PASS | PASS |
| object motion | `motion_B`, `motion_B_contact` PASS | `motion_beams` PASS (the pieces no longer move; the beams are the moving objects) |
| `video_motion` | PASS. VID-PAN-SPEED warn 528.1 %W/s; VID-POPS f179, f183; VID-JITTER 0.0056 | PASS. VID-PAN-SPEED warn **76.69** %W/s; **no** VID-POPS; VID-JITTER 0.0306 (≤ 0.05) |
| `media_beatwindows` | PASS | PASS |
| `media_planwindows` | FAIL | FAIL. The black and freeze windows are the designed opening, holds and exit (0–0.67 s black; freezes 10.2–10.75, 11.5–12.2, 12.2–14.25 s), plus black at 14.5–14.625 s (f349–351, mean luma 2–3, while the cut closes into its hairline). No frame is missing (360 frames) |
| PSE proxy, not certified (frame-mean relative luminance) | 0 transitions in any 1 s; peak 0.168 | 0 transitions in any 1 s; peak **0.327** at f146 |

The blocking stage stays FAIL in `gates.json` because of the identity bevel (D-8) and type reports, as in v01 and v02.

## 3. What I saw (OBSERVED on the sheets in `sheets/`, with measurements where I made them)
- **Corridor f146–158.** It reads as the reference's field: wall-to-wall slanted streaks, red near, then orange, gold
  and white-gold. Lit share 0.37–0.79.
- **The bars thin and go out (f158–178).**
  - One gold bar is left from f174. Two or three faint thin streaks are still visible at f174–176 and are gone by f178.
  - Some near bars are wide (up to 0.045 m) and read as flat orange boards rather than streaks (f162–172).
  - Fading white-gold bars go **grey**. MEASURED: the share of lit pixels that are dim and grey (saturation < 0.25,
    luma 40–170) rises from 0.09 at f156 to 0.16 at f160, 0.20 at f168 and 0.24 at f176. INFERRED cause, not tested:
    a low-saturation colour losing strength reads grey, not gold.
- **Build f181–236.**
  - The bar widens into the gold Bridge, which runs off the top right of the frame until about f192 while camera B
    pulls back.
  - From f200, red streaks rise from the lower left and orange streaks fall from the upper right. They read as short
    dashes or sparks more than as beams converging on a shape.
  - Each pillar fills in behind its streaks, so the build reads as "drawn by light". The pillars are complete by
    f232, with the Bridge still gold light.
- **Keystone and seal f240–248.**
  - The keystone's gradient sweeps up while the cut fades up as a **neutral grey shape**. MEASURED, cut pixels:
    median luma 91 (f240), 160 (f242), 211 (f244), 243 (f246), 255 (f248); about 690–720 px.
  - At f240–242 it reads as a grey triangle in the notch: the "dim light reads as a flat plane" problem found in the
    sparse proofs, but now only about 4 frames long.
- **Exit f340–358.**
  - The faces and type dim through maroon and brown (f344–349) while the cut stays white.
  - The cut closes into two hairlines (f350–351), the hairlines shorten (f352–357), and the frame is black from f358.
  - The glow at f351 is slightly green. MEASURED: mean RGB of the pixels with luma > 8 is (38, 42, 38). The hairline
    colour is #FFF4E2, so the cause is not known and was not tested.

## 4. Critic notes, checked against measurements
Two zero-context critics read only `review/`: `review/critic_1.md` and `review/critic_2.md`. Both are recorded in
`gates.json` as evidence, never as a gate. Below is each claim as they made it (OBSERVED or INFERRED) and what my own
check found.
- **VERIFIED:** a test reproduced the claim or its cause.
- **CONTRADICTED:** the measurement says otherwise.
- **Real time:** the claim needs viewing at normal speed.

**Both critics independently named the same most important problem: the light in the cut stops being light just as
the camera pushes into it (f127–145).**

| # | Claim (critic) | Check | Verdict |
|---|---|---|---|
| 1 | The V dims from white to cream, peach, then a salmon triangle with a dark brown rim; the entry reads as a crash into a plate, then a pink flash (both) | **Diagnostic re-renders** (`diag/diag_sheet.png`, script `diag/diag_render.py`) of f138 and f142 with one element removed at a time. The `full` variant matches the delivered frames exactly (mean difference 0.0).<br>• With the bars removed, the cut card alone is one flat **orange** triangle at f138 (median RGB 242,136,60) and one flat **brown** triangle at f142 (156,85,35). It covers 19 % and 35 % of the frame, and the frame centre (the push's aim) is inside it.<br>• With the cut cards removed, the flat triangle is gone.<br>• With only the mark's pieces kept, both frames are black: the pieces' walls are **not** the rim.<br>• At the frame centre, luma peaks at 253 at f130, then falls: 200 (f134), 162 (f138), 121 (f142), 37 (f146). Meanwhile the 95th percentile outside the centre rises from 215 to 241. **From about f134 the cut is no longer the brightest thing in frame.**<br>**Cause:** the plan keys. CUT_U fades 4.5 (f118) → 1.6 (f134) → 0.6 (f140) → 0 (f146), and CUT_WARM turns the cut warm over f122–136. This is my P1 ("fade instead of hide"). It turned a hard drop into a dim warm plane, which is the same failure as the new lesson below. | **VERIFIED**, both the symptom and its cause |
| 2 | The bar field is "re-dealt" every frame and may strobe (critic 1) | VID-POPS 0, VID-JITTER 0.0306 (≤ 0.05). Whether it strobes cannot be measured from stills; motion blur at the motion stage is the real test | Real time; not tested |
| 3 | No red-near / gold-far order is visible; f145–150 reads pink-salmon (critic 1) | In code, colour does follow depth: bucket = int((y − y0)/5 m × 8 ± 0.8). But each bar goes out at a random frame in f156–178, whatever its depth, and the bars are added on top of each other, so overlapping near bars sum toward pink. INFERRED from the code; the depth-coloured test render was not made | Partly VERIFIED (the order is jittered and blended) |
| 4 | Grey bars and flat orange slabs (both) | Dim grey share of lit pixels: 0.09 (f156) → 0.24 (f176). Bar widths run to 0.045 m. The greys are the white-gold bucket (#FFF0D6, saturation 0.16) losing strength | **VERIFIED** (§3) |
| 5 | The bars do not go out one by one (both) | Lit components, every 2 frames from f168: 20, 16, 14, 8, 5, 1. That is about 2–3 a frame. 420 bars go out over f156–178, about 19 a frame on average (most are small and far) | **VERIFIED** |
| 6 | At f180/181 the bar becomes longer and shallower: a near-match that does not match (critic 1) | Bar f180 → f181: angle 53.7° → 53.6°, length 190 → 190 px, centroid (194.3, 71.4) → (194.4, 71.2). The cut matches within 0.2 px. The change starts at f182 (lit px 1297 → 2566 → 3714), where the bar widens fastest (BRIDGE_THIN eases out from f181). Pan speed across the cut is 4.3 %W/s; it is 79.2 and 74.1 at f182–184, where the flow estimator reads the widening as motion (INFERRED). The "271 %W/s" read off the chart is not in the raw data | **CONTRADICTED** for the cut. The fast widening at f182–184 is real |
| 7 | The Bridge "made of light" is a flat cream shape with no glow, cropped by the frame top, and holds still f187–200 (both) | Camera B progress: 0.006 (f187), 0.04 (f193), 0.13 (f200); the min-jerk start barely moves for 12 frames. The Bridge light is 1.3 × #FFD08A; only its red channel passes the glare threshold of 1.02 (lowered from 1.8 in the sparse proofs, where it rendered 11–14 % pure white) | **VERIFIED** |
| 8 | The beams read as a spray of short dashes (both) | Red streak components at f204–216: median 3.6–14.9 px long (1–5 % of frame width) | **VERIFIED** at this stage. Blur at the motion stage will lengthen them |
| 9 | The keystone order (colour, then light out, then cut white) is squeezed into about 8 frames, and the cut fades up as a grey triangle (both) | CUT_B ramps f238–248 and **starts before** the keystone's sweep (f240–247; seal f247). Cut pixels have median luma 91, 160, 211, 243, 255 over f240–248. The notch is black f222–238 because the cut is kept dark (the sparse-proof fix), so the block reads as an "M" until the seal | **VERIFIED** |
| 10 | The glint is missing; the hold is dead (both) | Pixels that change by more than 20 levels against f286, f283–342: never more than 22 px. The largest change is 204 levels on 10 px at f313. So the glint exists but is a few pixels at 320×180, as v01's critics found (2–49 px) | **VERIFIED**: too small to read |
| 11 | The exit shows two hairlines and two dots, not one hairline and one last spark, and does not land where the opening spark was. Black for only 3 frames (both) | Lit components: 2 in every frame f350–357, 0 from f358. The f13 spark is at (0.442, 0.567) of the frame. The nearer f357 dot is at (0.449, 0.470), **0.097 of the frame height (17 px) higher**: camera A's opening framing (tilted up at the notch) is not camera B's lock-up framing. The exit spark is keyed (f353–358) but sits on the hairline's end, so it never shows as its own point | **VERIFIED** |
| 12 | The hairline opens into the V in about 2 frames (f25–27) (both) | Bright px f24–31: 182, 182, 492, 712, 830 … The ×2.7 step at f25→26 is TEAR-MAXSTEP 0.418 (passes ≤ 0.6). The tear is keyed over f25–28. This is D-20, still open | **VERIFIED** (by design; D-20) |
| 13 | The lower cut overlaps the opening instead of coming "a moment later" (critic 1) | HAIR_L_LEN starts at f26, right after HIT 1 (f25). HIT 2 is at f32 (P7: 7 f apart, as proposed in v02 §6) | **VERIFIED** (by design) |
| 14 | The faces fill through muddy brown (both) | Saturation and value of the faces at f44: red 0.27 / 61, orange 0.35 / 56. At f62: 0.65 / 100 and 0.67 / 108. At f84: 0.77 / 165 and 0.73 / 182. INFERRED cause, not tested: the cut's white glare veils the dim faces | **VERIFIED** symptom |
| 15 | The first act (f37–108) is nearly static (both) | SPEED_A is 0 until f73 and 0.3–0.52 m/s until f103. The critic measured the block 44 → 49 px of 160 over f73–108. Unchanged since v01 (the reference's "readable hold") | VERIFIED; a choice for the Director (D-23) |
| 16 | The halo spills over the mark's top edge (f33–110) (both) | The cut is at strength 4–8 then, with fog glow. Not measured | Not tested (look-dev) |
| 17 | The hairlines' colour wanders (both) | Mean hue of the pixels with luma > 30: f19 4° (pink), f23–25 51–57° (yellow), f351 103° (green). Saturation is only 0.05–0.17. The hairline colour is #FFF4E2 (about 37°). Cause not tested | VERIFIED as small; cause unknown |
| 18 | MICAF is smaller and weaker than STUDIOS (both) | The type is traced from the received logo (identity report); this is the logo's hierarchy, not a v03 change | Not a v03 issue |

## 5. Proposals for v04 (only if the Director asks for them)
All are blocking changes at 320×180. Each comes with the check that would prove it.
- **V1. Keep the light in the cut until the camera is through it.** This answers critic issue 1 and the one most
  important problem both critics found. Today the cut card dims and warms as the camera arrives (VERIFIED in §4), so
  it reads as a plate. The options, with my recommendation first:
  - **V1-a (recommended): white edges around an open window.** The cut's white moves to its edges (a 2–3 px rim of
    light that stays at full strength), and its interior goes clear, so the bright bar field shows through the notch.
    The diagnostic render without the cut card already shows this window (f138 noCut). It avoids both v01's white
    flood and v03's dim plane.
  - **V1-b: white all the way through.** The cut stays white and brightens to the crossing (f147–148). Risk: v01's
    white flood (white share 0.567 against the limit of 0.6; lesson "A white-hot cut kept at full strength through a
    push floods the frame white").
  - **New check PLAN-CUT-LEAD:** every frame f100–146, the luma inside the cut is at least the 95th percentile outside
    it. v03 fails from about f134.
  - Sparse proof every 2nd frame f120–150 before the full render.
- **V2. Bars of light, not boards or grey.**
  - Cap near-bar width at about 0.02 m.
  - Fade the light colours through amber, not by strength alone.
  - Let the last 12 visible bars go out one a frame (f167–178), nearest first.
  - Checks: dim-grey share ≤ 0.05 over f156–178; lit components step down by at most 1 a frame over f167–178.
- **V3. The keystone in the intent's order.** The keystone's sweep runs f240–247 and seals at f247. Only then does the
  cut light, in 2–3 frames, starting from its glare edge, so the grey ramp is ≤ 2 frames long.
  - Checks: the cut starts no earlier than the seal; frames with neutral cut pixels at median luma 40–170 ≤ 2.
- **V4. One hairline, one last spark, then real black.**
  - The lower cut closes first (f342–347). Then the upper cut closes into its hairline and runs back to T1
    (f347–352), and the spark goes out at T1 (f352–355).
  - Starting the exit 5 frames earlier keeps the hold at 2.22 s (≥ 2.2) and leaves about 8 frames of black.
  - Checks: one lit component f348–355; the last lit pixel at T1; black ≥ 8 frames.
  - Whether the end lands on the opening spark's exact pixel is D-22.
- **V5. A bar that becomes light.** Camera B leaves the cut already moving (a shorter ease-in), so the Bridge does not
  sit cropped f187–200. The Bridge gets an edge glow without raising its fill toward white.
  - Check: camera B progress ≥ 0.10 by f193 (now 0.04).
- **V6. The faces fill by a sweep, as the pillars do in shot B.** They should not fade in uniformly through brown.
  - Check: face saturation ≥ 0.6 whenever its value is ≥ 40 (f44 now: 0.27–0.35).
- **V7. A glint that can be seen.** A travelling highlight at least 2 % W long with glare.
  - Check: at least 60 px changing by more than 20 levels for at least 12 frames at 320 px (now at most 22 px).

**Not proposed: strobing in the bar field.** It needs normal-speed viewing and motion blur, which is the motion
stage's job.

## 6. Decisions for the Director
- **D-19 (v03).** Is v03 back on the Netflix reference? Revise with which of V1–V7 (and V1-a or V1-b)? Or stop at v03?
  Nothing is approved; a "go" here is a go-ahead to revise, not an approval.
- **D-17 (join).** v03 cuts on the one remaining bar, as the reference ends on one bar. JOIN-MATCH 0.971; the bar
  matches within 0.2 px. Keep it?
- **D-20 (tear speed).** Still open: the hairline opens into the V over f25–28. Both critics flag it as a possible pop;
  it measures ×2.7 in one frame. Keep, or slow to about 6 frames?
- **D-16 (QC exemptions).** Three items:
  - VID-PAN-SPEED warns at 76.7 %W/s (v02: 528.1), from the bar field and the Bridge widening.
  - media_planwindows reports the designed holds and fades as freezes and black.
  - PLAN-ENTRY-STEP fails at +9.6, a rise. Keep ≤ 8 for rises too, or limit drops only (v02's fault was a drop of
    26.1)?
- **D-22 (new).** Should the last spark land on the exact pixel of the first one? It is 0.097 of the frame height
  higher today because the opening and lock-up framings differ. The routes:
  - lower the lock-up composition by that amount;
  - start camera A in the lock-up framing and tilt toward the notch during the hold (this costs NOTCH-CENTROID drift);
  - accept the offset.
- **D-23 (new).** The first act holds almost still for about 3 s (f37–108), as the reference's readable hold. Keep it,
  or start the slow push from f33 (T-CAM-08 curve) so the move is always visible?
- **Still open:** D-1 (vector logo and fonts), D-4, D-5, D-6, D-8 (bevels), D-11.
- **No paid generation is authorised;** nothing used any.

## 7. Lessons added (`lessons/entries/`)
- "Near-white emission at a fraction of its strength reads as a flat beige or grey plane, not as light" (verified). It
  covers the beige cut, the grey bars, the grey keystone ramp and the push entry: the thing the camera travels toward
  must stay the brightest thing in frame until the camera is through it.
- "Two complementary sweep masks clamped at 0 leave a dark seam where they meet" (verified).
