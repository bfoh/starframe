# Director checkpoint H02: three hero keyframes (22 Nov 2026)

**Nothing here is approved.**
- No new animation was rendered, and the camera spline was not touched.
- Nothing was sent to Seedance, and no paid generation of any kind was used.
- Every render is 1280x720 (look-dev stills, Cycles CPU, nice 19), below the 1920/1080 gate.

You asked for "the three cinematic keyframes, their Blender scenes, a reference-to-design analysis and a proposed shot
plan". Here they are, then I stop.

## Look first
| What | File |
|---|---|
| **A, The Impossible Surface** | `hero/renders/A_v2/A_0001.png` |
| **B, The Monumental Discovery** | `hero/renders/B_v1/B_0001.png` |
| **C, The Hero Revelation** | `hero/renders/C_v3/C_0001.png` |
| The three side by side | `hero/review/H02_keyframes_sheet.png` |
| Blender scenes (open and render as-is) | `hero/scenes/hero_A_v2.blend`, `hero_B_v1.blend`, `hero_C_v3.blend` (one script builds all three: `hero/scripts/hero_scene.py`; the exact options are in each `renders/*/plan.json`) |
| Reference-to-design analysis | `hero/REFERENCE_TO_DESIGN.md` |
| Proposed shot plan (paper only) | `hero/SHOT_PLAN_H02.md` |
| Simulated-composite validation (§1, final) | `review/SIM_COMPOSITE_VALIDATION.md` |

All three use the letters exactly as in H01: the C2 PRESTIGE WIDE REFINED outlines, 20 m tall, 0.6 m gold bevel,
built by script. Nothing was regenerated or redrawn.

## Gate A: artistic quality (your decision; the numbers below cannot pass it)
### A, The Impossible Surface
- **What it is:** a 50 mm macro from below the S's spine, f/2.8. Gold bevels sweep diagonally across a black void,
  with a red underglow.
- **MEASURED** (`hero/qc/light_qc_A_v2.md`, `light_qc_A_bevel_gold.md`; masks from the ID pass: fronts, bevels and
  sides separated):
  - Whole letter surface (87 % of the frame): CLIP **2.81 % FAIL**, HIGHLIGHTS 0.35 PASS, FORM-RANGE 0.95 PASS,
    SEPARATION 0.39 PASS.
  - **Every clipped pixel is on the gold bevel.** The white front clips 0.01 %.
  - On the bevel alone: CLIP **7.1 % FAIL**, GOLD-HUE 39.4° PASS, GOLD-SAT 0.67 PASS. The glints burn out to
    yellow-white where they are brightest.
  - Lowering exposure by 0.3 stop (v1 → v2) moved CLIP only from 3.07 % to 2.81 %, so these are hot specular glints,
    not a general level.
  - Render: 160 spp, 249 s.
- **OBSERVED, mine:**
  - The word cannot be read, and no whole letter is visible.
  - The largest single area is the flat white front of the S. It is evenly lit, so it reads as a card, not as shaped
    light.
  - **The gold bevel's highlight wobbles along its length** (left third of the frame).
    - Cause (outline statistics MEASURED, the link to the wobble INFERRED): the traced S outline turns unevenly from
      vertex to vertex (median 2.2°, p95 8.6°, max 17.7° per 0.2 m step). At macro scale, a mirror-like bevel shows
      every step.
    - It cannot be fixed by lighting alone without making the gold dull: a raking test turned it brown (probe
      `p12_Aa`).
    - Smoothing the outline is a brand-geometry change, so it is your decision (D-H2-1).

### B, The Monumental Discovery
- **What it is:** a 20 mm lens at 1.2 m eye height beside the Y, looking back along the word over a dusk plaza of
  2.4 m stone slabs. A low sun comes from the front-left, with ground haze.
- **MEASURED** (`hero/qc/light_qc_B_v1.md`):
  - LIGHT-CLIP 0.34 % PASS, HIGHLIGHTS 0.26 PASS, FORM-RANGE 0.77 PASS.
  - Bevel alone: CLIP 2.0 % (at the limit) PASS, GOLD-HUE 29.6° PASS, GOLD-SAT 0.65 PASS.
  - Fronts: median RGB (0.788, 0.729, 0.627). They are warm because the sun is low; this is intended for the dusk beat.
  - **LIGHT-SEPARATION 0.04 FAIL.** The mean brightness of the letters (white fronts plus dark sides) is close to the
    bright haze behind them. OBSERVED: the silhouettes still separate by local contrast (dark side walls against
    bright haze), but the measure does not see that.
  - **Horizon (your "no floor horizon intersecting the letters"):**
    - The horizon is at row 504. Where it meets a letter, it sits 6.3 % of that letter's height above the letter's
      visible foot (median; max 8.9 %), in 183 letter columns.
    - So it touches the feet, not the bodies. In H01 it crossed the lower half.
    - Whether "touching the feet" is acceptable is yours to say (D-H2-2).
- **OBSERVED, mine:**
  - The scale reads, because the slab grid acts as a ruler.
  - The left 40 % of the frame is empty haze. It gives air, but it is empty.
  - The craftsmanship detail is limited to the gold bevel. The fronts and sides are plain.

### C, The Hero Revelation
- **What it is:** a frontal 28 mm view from 1.5 m, with zero pitch and a vertical lens shift. The word stands on a
  dark infinity cove with a soft reflection. A light pool sits on the navy wall behind it. Gold outlines come from a
  top strip and from side strips mirrored by the bevels.
- **MEASURED:**
  - **Proportions:** the front and bevel silhouette was compared with the C2 outlines projected through this camera
    at bevel depth: IoU **0.9924**, boundary p95 **0.405 %** of letter height (1.0 px), precision 0.998, recall 0.994,
    all PASS (`hero/qc/sil_C_d0.6.md`). The control at the front plane fails (0.933), as expected.
  - **Size:** 79.6 %W, centre x 0.499, y 0.439.
  - **Fronts** (flat faces only): median RGB (0.886, 0.878, 0.871), against the brand warm white #F7F6F2 ≈
    (0.969, 0.965, 0.949). Same hue balance, about 9 % darker. Clipping 0.00 %.
  - **Light** (`hero/qc/light_qc_C_v3.md`):
    - CLIP 1.82 % PASS over the whole letters. **All of it is on the gold bevels:** bevel-only CLIP **7.0 % FAIL**,
      GOLD-HUE 37.8° PASS, GOLD-SAT 0.43 PASS. The top strip burns the top-edge glints out.
    - FORM-RANGE 0.91 PASS.
    - SEPARATION 0.48 PASS.
    - **HIGHLIGHTS 0.57 FAIL.** That rule is written for metal, and here half the subject is near-white flat fronts
      (fronts 50 %, bevels 26 %, sides 24 % of the letter pixels). I report it rather than tune it away.
  - **Horizon:** there is none in frame. The floor bends into the wall.
- **OBSERVED, mine:**
  - The strongest of the three.
  - The fronts are clean and even: premium, but quiet.
  - The reflection fills the lower 40 % of the frame. It is soft, but it is a familiar device. Your note on
    "plastic-looking reflections" may apply (D-H2-3).

## Independent critic (zero context; evidence, not approval): `hero/review/CRITIC_NOTES_H02.md`
- **It agrees on:**
  - A is unreadable but its gold is lumpy and its white face flat;
  - B has the strongest scale;
  - C is the closest to its brief but its fronts are evenly lit.
- **New findings, checked by measurement:**
  - **C's floor/wall seam runs tangent along the letters' feet.** MEASURED: a luma step from 0.028 to 0.080 at rows
    435–439; the letters' bottom row is 438. It does not cross the letters, but it is a line at their base.
  - **C's red reflection under the T is a sharp saturated streak** (x 205–225), unlike the other soft reflections
    (OBSERVED).
  - **B:**
    - its brightest area is the empty horizon glow (OBSERVED);
    - its gold is warmer than the brand gold (MEASURED: 29.6° against 37.0°);
    - T, I and P are crushed into about 110 px.
- **Claims that did not hold:**
  - C's fronts are not cool (they are slightly warm, about 9 % darker than the brand white).
  - A's gold is the same model as C's (one build call).
  - C's dark offsets are mostly the letters' own side walls, not shadows on a backdrop.
  - The S–Y spacing is the C2 logo's own.
- **Its main point, which I think is right:** as they stand, A (no world), B (dusk plaza and fog) and C (navy cove)
  are three different worlds. `SHOT_PLAN_H02.md` says the light carries the change (sunset → theatre), but no still
  shows how the plaza becomes the cove. That transition is an open design question, not a solved one (D-H2-4).

## Gate B: hybrid feasibility (not opened this round, by your instruction)
- **Known:** the hybrid tools work on a **simulated** plate.
  - Identity pixels are exact (COMP-IDENTITY-EXACT PASS).
  - The plate's own letters fringe outside the Blender outline in fast motion: the best composite drifts 1.86 px,
    which is a FAIL.
  - Full report: `review/SIM_COMPOSITE_VALIDATION.md`.
  - **This does not show compatibility with real Seedance footage.**
- **Not known:**
  - whether Seedance follows our camera (tracking was never measured on real output);
  - how a real plate's light and colour sit against the Blender letters.
- **What would open it:**
  - your approval of A, B and C;
  - then the H02 reference kit (`hero/SHOT_PLAN_H02.md`);
  - a fresh read-only check of the connected model's reference limits;
  - and, only with your recorded authorisation (still open from H-4..H-6), one paid test on the 2 s "Rise" section.
- **Design choices that lower Gate B risk, already in the shot plan:**
  - slower letter edges;
  - a letter-free or neutral-letter plate;
  - Seedance limited to sky, haze and plaza.

## Decisions for the Director
| # | Question | Options |
|---|---|---|
| D-H2-1 | **A**: approve, or revise with notes? And may the traced outline be curvature-smoothed for macro shots? This is a geometry change, checked by silhouette IoU at the lock-up. | approve / revise / smoothing yes or no |
| D-H2-2 | **B**: approve, or revise? Is a horizon touching the letters' feet (6–9 % of their height) acceptable? | approve / revise / lift the camera so the horizon sits below the feet |
| D-H2-3 | **C**: approve, or revise? Is the reflection's strength right? Should the seam along the feet and the sharp red streak under the T go? Should the fronts get a shaped gradient? | approve / weaker reflection / no reflection / revise with notes |
| D-H2-4 | **Shot plan concept**: one shot told by light (surface → monument → revelation, moving *across* the word, not away from it)? 10 s or 9 s? And how should B's plaza become C's cove: one world for both (for example a plaza at night with the cove look made by light and haze), or a designed transition? | approve the concept / revise / choose the world rule |
| D-H2-5 | Still open from H01: is **C2 PRESTIGE WIDE REFINED** the exact approved upright TIPSY geometry (H-1)? All three keyframes depend on it. | yes / name another |
| D-H2-6 | Gate B route for the contamination problem: letter-free plate, neutral-letter guide, or decide after the first real plate? | choose / later |

## Cheapest fix for the clipping (not done; it changes the look, so it waits for your notes)
- Lower only the glint sources (C: top strip and side strips; A: the long strip) by about 40 %, and re-measure
  bevel CLIP.
- The fronts, which are lit by the key, would not change.
- About 4 minutes per still.

## Process notes
- I rendered stills directly at 1280x720 after 320–640 px probes. That is the look-dev still stage. No blocking or
  motion stage applies to a still.
- Corrections made this round:
  - The clean-ring "VERIFIED" claim was wrong (a circular test). It is corrected in the skill reference, the capability
    report, checkpoint H01 and memory.
  - Checkpoint H01's placeholders were filled.
- Skill tests: 10 / 10 pass after this round's tool changes (`docs/TEST_RESULTS_blender-seedance.md`).
- Measurement correction during this round: my first gold check on A used the side walls by mistake (the ID pass
  coded fronts and bevels the same). Bevels now have their own ID code. The identity silhouette mask is unchanged
  (0 of 110,430 px differ), and all bevel numbers above come from the corrected masks.
- Lessons added:
  - clean ring and circular test;
  - sharp masks against a blurred beauty;
  - grazing-floor Fresnel and rim wash;
  - macro outline wobble.
- Disk: 99 % full, 3.3 GB free at the last check. The render guard stops at 3 GB.
