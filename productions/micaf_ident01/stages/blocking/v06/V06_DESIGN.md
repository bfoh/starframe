# MICAF ident 01, blocking v06: the strands emanate from the M (V22), the dark window (V20) first

**Status (1 Dec 2026): a design for a blocking revision. Nothing is approved.**

## The Director's words
After the v05 report, I asked "Build v06 with V20 (darker window) first?". The Director answered **"Yes, build v06"**,
then added **"let the strands emanate from the M"**.

Both are go-aheads to revise. Neither approves any stage.

**How I read them (INTERPRETATION, stated so the Director can correct it):**
- "Yes, build v06" answers D-29. I read it as v05 report §7 with V20 first: **V20, V21, V14, V15, V16, V17**.
- "let the strands emanate from the M" is a new direction. I call it **V22**:
  - in v05 the strands split out of one hairline seen through the open cut, apart from the mark;
  - in v06 every strand leaves the M's own face.
- **V18 is superseded by V22.** V18 proposed a more visible hairline inside the window. In v06 the first strand leaves
  T1 on the face, so there is no separate hairline in the window.
- **V19 is folded into V22.** The first strand and the cut's light use a deeper gold, #FFB35C (v05's pale gold read
  grey-tan).

## Not decided, so unchanged in v06
- **D-27 (more time for the strands).** Not answered. The 15 s runtime and the strand act's frames (f104–198) stay.
- **D-28 (beat 7, the living hold).** Not answered, not built.
- **D-25 (exit time)** and **D-23 (first-act timing).** Unchanged.
- **D-16 (QC exemptions).** Not answered, so no recorded check changes its rule:
  - PLAN-WINDOW-TEXTURE stays, although V20 makes the window dark rather than textured. It is expected to fail by
    design, and the report will say so (a proposal to retire it goes under D-16).
  - PLAN-ENTRY-STEP keeps ≤ 8.
- **Also unchanged:** D-17 (the cut on the last strand), D-20 (the tear), D-22 (the end spark at T1). Still open:
  D-1, D-4, D-5, D-6, D-8 and D-11.
- **No paid generation.** The strands, like all brand geometry, are built by script.

## What changes (v05 → v06), and the check that proves each
| | Problem in v05 (v05 report §5–§7) | v06 | Proving check (`scripts/plan_qc.py`) |
|---|---|---|---|
| **V20 (first)** | The cut never reads as a dark window (both critics). VERIFIED cause: the rims' Fog Glow (rim strength 4.0) | Rims at 1.0 in shot A (`RIM_A`). They fade with the faces f141–146 | **PLAN-WINDOW-DARK** (new): median share of px with luma < 20 inside the upper cut, f108–135, ≥ 0.4 |
| **V22** | The Director: the strands should come from the M | `strand_emanate()` (below). Each strand leaves the face at its own point, in the face's colour there, and runs toward the lens | **PLAN-EMANATE-OUT**: the lit share outside the M's silhouette, f118–135, ≥ 0.005. **PLAN-EMANATE-ROOT**: ≥ 90 % of that light in shapes touching the M. **PLAN-EMANATE-HUE**: left of the vanishing point ≥ 5° redder than right. The v05 strand checks (VP, TURN, ORDER, CONT, WHITE) stay |
| **V21** | The last strand was a 4–5 px tapered static blade (critic; CONFIRMED) | One thin edge-to-edge strip. In shot B, `BridgeStrand` draws in to the Bridge's length while the Bridge widens out of it (`THIN_K` 0.12 → 0.045). In shot A, `LastBar` is its homothety about each camera, and widens 0.6 → 1.0 with the push f189–198 | **PLAN-LAST-THIN** (new): its width ≤ 1.5 × the wall's median. **PLAN-LAST-EDGE** (new): it touches ≥ 2 borders. PLAN-LONE-BAR, JOIN-MATCH stay |
| **V14** | The end spark was 0.86 px and never glared | The exit spark at 3× radius over f347–354; the opening spark is unchanged | PLAN-EXIT-SPARK |
| **V15** | The glint's bloom spilled above the block (406 px) | Peak strength 6 (was 10). Chosen by `diag/glint_test` (table below) | PLAN-GLINT-SPILL, PLAN-GLINT-SEEN |
| **V16** | Luma dropped 16.6 in one frame at the crossing | The faces fade f141–146 and turn transparent f137–146, so the lines behind them show through as they go: the M dissolves into its own light | PLAN-ENTRY-STEP (≤ 8) |
| **V17** | The keystone started before camera B settled (0.955) | Camera B lands f247 (was f250) | PLAN-KEY-CAM (≥ 0.97), CUT-ORDER |
| V19 (folded) | The pale gold strands near the VP read grey-tan | The gold is #FFB35C | **PLAN-GOLD-SAT** (new): median saturation of gold-hued lit px f150–158 ≥ 0.6 (PROPOSAL limit) |

### Every new check was run on v05 first (`stages/blocking/v05/qc/plan_qc_v06checks.md`, MEASURED)
| Check | v05 | Rule | Reads as intended? |
|---|---|---|---|
| PLAN-WINDOW-DARK | 0.00 (0.00–0.05 per frame) | ≥ 0.4 | Yes: it agrees with the v05 report's 0.00 |
| PLAN-EMANATE-OUT | 0.0003 | ≥ 0.005 | Yes: in v05 nothing is lit outside the M before the crossing |
| PLAN-EMANATE-ROOT | 1.0 (one frame with ≥ 30 px) | ≥ 0.9 | Not discriminating on v05: almost nothing is outside the M. It matters only once OUT passes |
| PLAN-EMANATE-HUE | +0.6° (one frame) | ≤ −5° | Yes: no left/right order in v05 |
| PLAN-LAST-THIN | 2.54 (7.75–8.25 px against the wall's 3.25 px) | ≤ 1.5 | Yes: it confirms the critic's "tapered blade" |
| PLAN-LAST-EDGE | 1 border | ≥ 2 | Yes |
| PLAN-GOLD-SAT | 0.488 | ≥ 0.6 | Yes: it agrees with "grey-tan" |

## V22: how the strands emanate (`scripts/blocking_a.py` `strand_emanate`, keys `STRAND_*` in `micaf_plan.py`)
- **One bundle on a camera-attached rig.** `StrandRig` follows camera A. Its axis is camera A's straight travel
  (P0 → AIM), so the lines are fixed to the mark while the camera pushes. Their vanishing point stays on the cut's
  centroid (AIM, 158.7, 71 px at 320) until f146. The rig's turn is held exactly until f146: a Catmull-Rom spline had
  moved the vanishing point 1.7 px at f120, which slid the roots on the face.
- **Roots on the face.** Every strand starts at a point on the M's face (`origins_on_face`: True), in the face's colour
  there (the brand gradient, red on the left to orange on the right, `STRAND_STR_C`).
  - The first strand leaves T1 in gold at f104.
  - Then groups leave outward from the cut, at f108, 112, … 132 (`STRAND_OPEN0`, `STRAND_OPEN_STEP`).
  - Each runs out toward the lens over 10 f with an ease-out (`STRAND_GROW`). How far it runs grows from 0.55 of
    the face's distance to the lens by f140 (`STRAND_REACH`).
- **Cone strands.** Each strand's width grows with distance from the camera (apex at the camera), so on screen it
  keeps 1.0–2.2 px from root to lens. Constant-metre strands had made 5–20 px wedges toward the lens (proof 1).
- **A depth window in the shader** shows only the part between the face and its tip. Beyond the mark's plane, the
  same lines stay hidden until `STRAND_FILL` (f136–150), when they open as the faces clear. Strands nearer the lens
  than 0.25 m fade out.
- **The crossing (V16).** The faces turn transparent over f137–146 (a Mix with a Transparent shader) and fade
  f141–146, so the whole bundle shows with the camera inside it.
- **The wall.** A quarter spin about the bundle's axis over f148–168 maps the strands that left the face **below**
  the cut onto the wall, sorted by face colour. MEASURED in the proof: the wall's x-vs-across Spearman is 0.995, with
  52 strands on the wall. From there, the v05 act continues: parallel turn, roll, push, gather, one strand left.
- **One disclosure.** The roll's end angle is now 54.97°, against v05's 53.73°. The last strand is a strip along the
  Bridge's key axis (u_key) instead of the projection of v05's bar.

### Grammar, not trademark
This is the reference's grammar: the mark gives off its own lines of colour, and the camera travels into them. It does
not use the N, the ribbon, Netflix's colours or its sound. The palette is MICAF's own gradient.

## What the key-frame proofs found before the full render (`_proof1`…`_proof5`, kept as diagnostics)
| Proof | Found (OBSERVED in frames / MEASURED) | Change |
|---|---|---|
| 1 | Constant-metre strands became 5–20 px wedges toward the lens and reached the frame edge at once | Cone strands (constant screen width); `STRAND_REACH` keys how far they run |
| 1 | Overlapping orange strands read yellow-white | Gradient strengths lowered toward orange (`STRAND_STR_C`) |
| 2 | The burst after the crossing reached mean luma 112 | Falloff k 8 → 4 m (`STRAND_FALLOFF_E`) |
| 2–3 | Luma rose +11.7 in one frame, f144–146. VERIFIED at f144: the fading faces stayed opaque and hid the revealed lines, which then appeared at once | The faces get a Transparent mix (`add_fade_alpha`) |
| 4 | Clearing with the fade (f141–146) still stepped +9.8 at f144 | Clearing starts earlier: `FACE_CLEAR_A` f137–146 |
| 5 | Largest step +7.2 (f142 → 143), −5.6 (f149 → 150) | Kept (rule ≤ 8) |

Proof 2 also MEASURED the near-white share of lit px at ≤ 0.006 over f146–198 (the strand act's WHITE rule ≤ 0.03).
Before f146 it is 3–9 %, from the white rims and cut cards.

### V15 glint test (`diag/glint_test.py`, `diag/glint_test/RESULT.md`, MEASURED on 7 sampled frames)
| Peak | Spill per frame (px) | Max | Sampled frames seen |
|---|---|---|---|
| 10 (v05) | 14, 406, 51, 0, 0, 20, 243 | 406 | 5 of 7 |
| **6 (v06)** | 0, 195, 0, 0, 0, 0, 84 | 195 | 5 of 7 |
| 4 | 0, 84, 0, 0, 0, 0, 14 | 84 | 3 of 7 |

No tested peak meets the 30 px rule. At 4 the glint starts to disappear. The spill is the compositor's glare (v05,
VERIFIED), so the rest of the fix is a glare mask at look-dev, not a dimmer glint. **PLAN-GLINT-SPILL is expected to
fail at about 195.**

## The intent given to the critics
It changes in two places:
- the open cut is a **dark** window with lit edges;
- the coloured strands **leave the M's faces** and run toward the camera, and the M dissolves into them as the camera
  crosses.
