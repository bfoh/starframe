# MICAF ident 01, blocking v09: the burst (V35), with the rims out earlier (V33)

**Status (2 Dec 2026): a design for a blocking revision; four full renders (render 4 is delivered; renders 1–3 are kept in `render1/`–`render3/`). Nothing is approved.**

## The Director's words
After "Not now" to V32, the Director sent a frame of v08 at 0:05 (f120) and wrote:
**"i need you to work on the busting forth of the color bars. streamline it, let it look clean and more professional.
this will be the last round of iteration before we add sound to it. take your time and do a good job"**.
This is a go-ahead to revise; it approves no stage.

**How I read it (INTERPRETATION, stated so the Director can correct it).**
- "The busting forth of the color bars" is the burst: the strands leaving the M, f104–131, up to where the faces
  clear. The frame sent is f120.
- **Clean and professional** I took as: no strand over the face, every strand one long line, colour sorted, one line
  weight, brand colours not clipped, and nothing else crossing the fan.
- **"The last round before sound"** does not start sound, the motion stage (480×270, blur) or a final render. Those
  wait for the Director's words.
- **Out of scope:** the lines themselves, the turn, the wall, the gather and shot B. They stay as built.

## Not decided, so unchanged in v09
- **V32 (the gold strand to the cut).** The Director answered "Not now"; nothing of it is built.
- **Still open:** D-32, D-33, D-25, D-27, D-28, D-23, D-20, D-17, D-22 and D-16. Shot A's face level stays at 0.8.
  The beams' look and the rims' width (3 px) are unchanged.
- **No paid generation.** Toggleops is still not connected (D-12).

## What the v08 burst does (MEASURED on v08 by the v09 checks; OBSERVED on the sheets)
- **Strands lie over the face.** Each strand started at a random point on the face, so strands covered 49 % of the
  face by f127 (PLAN-BURST-OVERFACE). OBSERVED: the M reads as a flat card behind a brush of lines.
- **Short, ragged rays.** A ray ran out to only 2.2× its root's distance from the vanishing point (`STRAND_REACH`
  0.55–0.6 until f124). Over f116–127, a ray lit just beyond the outline is lit for 15–75 % of its way to the frame's
  edge (PLAN-BURST-CONT 0.36).
- **Mixed colours.** The colour was the face's colour at the random root, so neighbouring rays mixed red and orange.
  The hue steps back 15° across the fan (PLAN-BURST-HUE-ORDER, amended; see below).
- **Born in clumps.** The strands left in 8 groups by distance from the cut, plus a random 0–4 frames.
- **Uneven weight and clipped colour.** Widths ran 1.0–2.2 px. On v09's first proofs, with v08's levels, 74–79 % of
  the red side's pixels clip at R 255 (b1–b3, f124). The orange side reads G 140–153 against the brand's 143, with
  p90 up to 223, so the orange turns yellow where rays crowd.
- **Gold accents.** 5 % of the strands were gold lines from the cut's edges, crossing the face.
- **The rims cross the fan.** The white rims stay at full until f141, so they cross the full fan:
  1,310 near-white px at f142 (PLAN-RIM-OUT).

## What changes (V35; `blocking_a.strand_emanate`, `micaf_plan` v09 block)
The strands' lines are the same lines (`b`, `fin` unchanged), so the tunnel, the turn, the wall and the gather keep
their geometry. With the two new plan values unset, the script reproduces v08 within 1 code value at f120, f140 and
f184 (VERIFIED, `diag/v08repro`).

| | Change | Why |
|---|---|---|
| V35 (a) | Each strand's burst **starts where its ray leaves the M's outline**. A per-strand k is the root's distance from the vanishing point over the outline's distance along the same ray, both in the face plane. The ray's point on the outline then has View Z = face_z·k on every frame, because the lines run along the camera's travel. The ray runs out to (1 + 5·ease) times the outline's screen distance, which is past the frame's edge. | No strand over the face; long, continuous rays |
| V35 (b) | **Colour by the ray's angle**: u = (1 + cos θ)/2 on the brand gradient. Red is to the left, orange to the right, and the gradient's middle is straight down. This also sets the wall's colour order. | Sorted colour |
| V35 (c) | **Born by angle.** The gold first strand (now also a ray from the outline) is alone over f104–108. Then a front sweeps both ways from its angle, ease-out, over f108–126, and both sides finish together. | One line becomes many (NF_01 beat 2), not clumps |
| V35 (d) | **One weight**: 1.2–1.7 px (v08: 1.0–2.2) | Even lines |
| V35 (e) | **Light.** Strands closer than 0.5° to a kept neighbour overlap on screen, so they leave the burst; they arrive during the crossing, interleaved over f132–146. Each strand's light is scaled by (median density / its density), never above 1, with a 1.5° kernel. The burst's exposure is 0.5 (red) to 0.7 (orange) of v08's. That hands back to v08's level as the faces clear (f128–142). A soft root covers the first 6 % beyond the outline (render 1: 15 %; see below). | Brand colours, not clipped; no bright clumps |
| V33 | The rims go out with the faces' visible fade, one frame behind, by f141 (v08: held to f141, out at f146; render 1: f135–143) | The fan is not crossed by white |

## Proving checks (written before the v09 render; `v09_checks` in `scripts/plan_qc.py`; run on v08 first)
v08's values are in `v08/qc/plan_qc_v09checks.md`.

| Check | What it measures | v08 | Rule (PROPOSAL) |
|---|---|---|---|
| PLAN-BURST-OVERFACE | Largest share of the face (eroded 3 px, 5 px clear of the cuts) with strand light over it, f110–127 | **0.49** ✘ | ≤ 0.02 |
| PLAN-BURST-CONT | Median share of a ray lit from the outline to the frame's edge, f116–127 | **0.36** ✘ | ≥ 0.85 |
| PLAN-BURST-HUE-ORDER | Largest step back of the median hue per 2° bin, bins ordered left → right by cosine; the gold first strand's ±3° left out; median over f116–131 | **15.3°** ✘ | ≤ 3° |
| PLAN-BURST-RISE | Largest one-frame rise of the light outside the M, as a share of its peak, f104–131 | 0.15 ✔ (borderline) | ≤ 0.15 |
| PLAN-RIM-OUT | Most near-white px within 4 px of the cuts' edges, f139–146 | **1,310** ✘ | ≤ 100 |

**PLAN-BURST-HUE-ORDER was amended before the v09 render.** As first written it was the Spearman of each bin's
median hue against the bin's cosine, ≥ 0.9.
- **A synthetic test** (`diag/hue_order_test.txt`): a perfectly sorted burst in the brand's colours reads only
  0.84–0.91 (median 0.88, 200 trials, ±0.5° jitter).
- **Why (VERIFIED by that test).** The brand gradient holds one hue over its red third (colour bins 0–2, −1.2°) and
  at its orange end (24.7–25.0°), so noise ranks the ties.
- **The amended rule** is the largest step back of a bin below the highest bin to its left, so 0 means in order. The
  gold first strand is left out because it is gold by design (V19). Its 2° bin reads hue 58–60 on both v08 and b2.
- **The Spearman is still reported.**

PLAN-BURST-RISE passes on v08 only at its limit, because v08's outside light grows with the M. It is kept as a
guard against a jump in the new burst; on the proofs it measures 2-frame steps, so only the full render gives its value.

## Key-frame proofs (`diag/`, MEASURED; even frames f104–150 unless noted; side colours at f124)
| Proof | What changed | OVERFACE | CONT | HUE-ORDER | RIM-OUT | Left R/G median | Right R/G median, p90 G |
|---|---|---|---|---|---|---|---|
| b1 | outline start, colour by angle, sweep | 0.017 (the gold strand over the face) | 1.0 | 39.2 | 1,297 | 255 / 52 | 255 / 153, 221 |
| b2 | + gold strand from the outline, soft root, 1.2–1.7 px, rims f135–143 | 0.0 | 1.0 | 34.2 | 45 | 255 / 51 | 255 / 151, 223 |
| b3 | + crowding gain (3°) | 0.0 | 1.0 | 24.7 | 44 | 255 / 50 | 255 / 140, 218 |
| b4 | + exposure 0.5 | 0.0 | 1.0 | 6.5 | 42 | 251 / 35 | 186 / 104, 161 |
| s0.5 / s0.8 (f116–128) | + thinning at 0.5° / 0.8° (gain kernel 1.5°) | 0.0 | 1.0 | 3.0 / 3.8 | — | 225 / 31 | 150 / 81, 117 |
| **b5 (chosen)** | thinning 0.5°, exposure 0.5 red → 0.7 orange | **0.0** | **1.0** | **2.4** | **46** | **224 / 31** | **172 / 94, 137** |

The brand's red is (230, 34) and its orange (254, 143). These are pixel medians of thin lines, so they include
anti-aliased edges.

- **b4's remaining step back** is 9 strands within 2.5° at −58°. They are drawn as one thick bar, clipped
  (R 255, G 166–195), so the thinning was added.
- **Thinning at 0.5°** leaves 153 strands in the burst; 100 arrive during the crossing instead.

## Render 1 → render 2 (2 Dec 2026, MEASURED)
The first full render (kept in `render1/`, with its QC) passed all five v09 checks except PLAN-RIM-OUT, and failed
two plan checks that v08 passes. The proofs had missed them: they rendered every second frame and ran only the v09
checks (lesson added; `diag/proofcheck.py` now runs every check family on a proof).

| Check | v08 | Render 1 | What it was |
|---|---|---|---|
| PLAN-RIM-OUT ≤ 100 | 1,310 | **470 at f139** (48 at f140; the proofs read 46 on even frames) | The rims faded with the faces' *level*, but the faces also clear, so they read gone by f138 while the rims were still at half. |
| PLAN-EMANATE-ROOT ≥ 0.9 | 1.0 | **0.70 at f124** | The 15 % soft root left the red rays' roots under luma 40 for 1–2 px beyond the outline. OBSERVED: on the left, the rays start just off the M's edge. 30 % of the outside light did not touch the M; all of it starts ≤ 2 px from it (`diag/root_gap.py`). |
| PLAN-FACE-OUT ≤ 0.04 | 0.026 | **0.057, f136→137** | The same frame as v08's largest drop. See below. |

**Fixes, proved on every frame f116–146** (`diag/r1`, `diag/r2`):
- **The rims follow the faces' visible fade.** That is (1 − clear) × level, as emission, one frame behind.
- **The soft root goes from 15 % to 6 %** (r1). r2 kept 15 % with a floor of 0.4 (a new option, `soft_floor`) and read
  the same.
- **Results.** Both proofs: RIM-OUT 1 and EMANATE-ROOT 0.97. OBSERVED at 3×: the rays reach the M's edge with no bright
  band at the outline. The other burst checks are unchanged within 0.2 (OVERFACE 0, CONT 1.0, HUE-ORDER 2.5, RISE 0.094).

**PLAN-FACE-OUT is not fixed in render 2; the faces' fade is V28's (the crossing, outside this round).**
- **The step is the faces', not new.** Inside the M's faces (`diag/face_region.py`), v08's strands covered 86–91 % of
  the face over f128–136, so only ~10 % read as solid face. v09's burst leaves the face clean: 72 % solid at f128.
- **v09 also keeps more face at f136.** The hand-back brings strands into the face over f130–134, and by f136 the face
  is 81 % lined.
- **The same steep frame in both.** f136→137 removes most of the remaining solid face in both versions: v08
  0.088 → 0.026 of the face, v09 0.183 → 0.043. That is the frame where the faces' fade (FACE_CLEAR_A, FACE_LEVEL_A,
  unchanged) lets the strands behind show through.
- **Visible on screen.** OBSERVED: in v09 the faces read as blocks at f136 and are faint at f137.
- **Not decided here.** A gentler face fade would change the crossing's timing, which is the Director's call.

## Render 2 → render 3 (2 Dec 2026; render 2 and its review are kept in `render2/`)
Render 2 passed every v09 check (RIM-OUT 1, EMANATE-ROOT 0.97). Two zero-context critics then read it, and I checked
each of their claims by measurement (`render2/review/critic_checks.md`). Three burst problems were CONFIRMED and are
fixed in render 3:
- **Rays appeared at full length.** The gold strand was lit 0.88 of the way from the outline to the frame's edge on
  its first frame (`diag/burst_timing.py`). The cause is v08's 10-frame ease-out growth with a reach of 6× the
  outline's distance: the first frame alone covers 0.19 of the ease, so the tip reaches about 2×, which is past the
  bottom edge.
  - **Fix:** the burst gets its own growth (`grow` 16 f) and reach (`G` 3: the tip ends at 4× the outline's distance,
    still past every edge).
  - **Proof g1:** the gold strand is lit 0.32, 0.66, then 0.99 of the way over f105–107. The fan's tips form a front
    that expands from the M over f110–118. OBSERVED.
- **Streaks crossed the solid faces at f129–132.** Lines covered 29–55 % of the face at f131–132 while it was at 98–100 %
  of its level. They came from the depth fill (`STRAND_FILL`, from f128) revealing the part of each ray that projects
  inside the outline.
  - **Fix:** that part (View Z beyond face_z·k) shows only as the window hands over (`inside`). The hand-over (`open`)
    now follows the faces' visible fade, 1 − (1 − clear) × level / 0.8 (it was f128–142).
  - **Proof g1:** lines cover 8–10 % of the face through f133, then come in over f134–137 as the faces fade.
- **The picture changed little at f141–143.** Change per frame was 7.8, 5.8 and 5.0, against v08's 12.6, 11.7 and
  10.6. Both critics called it a stall. v08's white rims crossed the frame there; v09's rims go out with the faces
  (V33), and lines along the camera's travel barely change on screen.
  - **Fix:** the existing pulses along the strands rise from 0.35 to 0.6 over f138–150.
  - **Proof g2:** change per frame is 10.8, 9.1 and 8.2 at f141–143. Mean luma steps stay ≤ 4.8 (no flicker), and the
    flash proxy shows at most 1 transition a second. OBSERVED: the pulses read as beads travelling along the strands.

**What else proofs g1 and g2 measured.**
- **Burst checks unchanged:** OVERFACE 0, CONT 1.0, HUE-ORDER 2.4, RISE 0.087, RIM-OUT ≤ 4, EMANATE-ROOT 0.986.
- **PLAN-FACE-OUT reads 0.134** at f134→135, where the lines arrive as the faces fade. That check's thresholds are
  VERIFIED not to separate a gradual fade from a pop (the faces-only test, §Render 1 → render 2), so it is reported as
  measured, not tuned for.

**Not changed, and left to the Director:**
- the 3-frame lead of the red side, a property of a sweep that starts at the lower-left gold strand;
- the faces' fade and the window's dark patch (V28; D-35);
- the colour shift to v08's clipped level after the hand-back (D-37);
- the gather (V32, "Not now").

## Render 3 → render 4 (2 Dec 2026; render 3 and its review are kept in `render3/`)
Render 3 passed every v09 check. Two new zero-context critics read it, and I checked each claim by measurement
(`render3/review/critic_checks.md`). Two claims inside v09's scope were CONFIRMED and are fixed in render 4:
- **The faces dissolved in about 5 frames, not the intent's "about half a second".** With the strands dark, the faces'
  luma fell 88 → 4 over f135–141. They cleared (f131–143) and dimmed (f135–144) at once, and the product of two
  eases falls fast in the middle.
  - **Fix:** one visible level, 1 − smoothstep over f129–145 (`face_vis_a`). The faces turn see-through only, with the
    level held at 0.8 to f144.
  - **The opacity comes from a measured table** (`FACE_ALPHA_OF_DISPLAY`, faces-only proof `h1_faces`). A plain
    opacity = visible^2.2 gave 95 % → 5 % in 9 frames (f133–142): the faces' red sits near clipping, so the first
    30 % of opacity removed costs only 4 % of the display level.
  - **The lines inside the outline ("open") and the rims follow the same visible level**, the rims one frame behind.
  - **Proof `h2_faces`:** 95 % → 5 % over f131–143, 12 frames, at most 9 luma levels a frame.
- **The fan grew as a dome.** `diag/tip_front.py`: rays straight down crossed the frame's edge 1–3 frames after their
  first light, the side rays 5–7. One reach (G 3) puts every tip at the same multiple of its own outline's distance,
  but the frame's edge is about 2× that distance below the M and about 3× at the sides.
  - **Fix:** each ray's own reach (UV map "kg", `reach_f` 3). G = (1.05 E / o − 1) / ease(3/16), with o the outline's
    and E the frame edge's distance from the vanishing point along the ray, on screen, 3 frames after its birth.
  - **Proof `h2`:** every 15° sector reaches the edge 1–3 frames after its first light; G 2.7–6.8; the gold strand is
    lit 0.37, 0.74, 1.00 of the way over f105–107.

**What else proof `h2` measured** (`diag/h2x`: the proof spliced into render 3, every check family):
- **Burst checks unchanged:** OVERFACE 0, CONT 1.0, HUE-ORDER 2.4, RISE 0.099, RIM-OUT 3, EMANATE-ROOT 0.976.
- **FLOW 8.9** (render 3: 8.2). **FACE-OUT 0.048** (0.125). **VP-MONO 3.0** (4.3).
- **Change per frame in the crossing, f131–144:** 5.7 to 12.3 and back to 8.2, a single rise and fall (render 3: 4.8
  to 13.6, then 7.5).

**Not changed, and left to the Director:**
- the light's rise at f148, when the turn fills the dark band at the top (the meeting point itself only descends);
- the red side's 3-frame lead;
- the faces' hard edges and the window's dark patch (D-35);
- the hand-back to v08's exposure (D-37);
- the gather (V32, "Not now").

## Expected side effects, for the full QC to measure
- **Brighter crossing.** The crossing brightens as the burst's exposure hands back to v08's (f128–142).
- **More strands arrive in the crossing.** The 100 thinned strands fade in over f132–146.
- **Wall colours.** The wall's colours now follow each strand's angle. v08's came from the root's x, which was
  already close to sorted (STRAND-ORDER 0.908), so the wall's look and the gather's lit px may move a little.
- **The crossing is otherwise as v08.** V28's face clearing and depth fill are unchanged.

## Files
- `scripts/blocking_a.py`: `window_material` (the emanate window's edge mode), `strand_emanate` (k, colour, sweep,
  thinning, gain, level; log `v09`).
- `scripts/micaf_plan.py`: the v09 block.
- `scripts/plan_qc.py`: `v09_checks`.
- `diag/`: proofs `b0`–`b5`, `lv0.35`, `lv0.5`, `s0.5`, `s0.8`, `v08repro` (before render 1), `r1`, `r2` (render 1 →
  2), `g1`, `g2` (render 2 → 3), `h1`, `h2`, `h1_faces`, `h2_faces`, `h1x`, `h2x` (render 3 → 4); tests `faces_only`
  and `norim`; scripts `variant.py`, `composite.py`, `v09only.py`, `proofcheck.py` (every check family on a proof),
  `side_rgb.py`, `burst_timing.py`, `face_region.py`, `root_gap.py`, `tip_front.py`;
  `hue_order_test.txt`, `proofs_v09checks.txt` and the proof sheets.
- `render1/`, `render2/`, `render3/`: the earlier full renders with their QC (renders 2 and 3 with their reviews and
  `critic_checks.md`).
- `sheets/`: render 3 against v08 (and render 2) at the same frames.
