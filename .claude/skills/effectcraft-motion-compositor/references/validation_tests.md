# Production validation: Tests A, B and C, COOK evaluation, next steps (21 Nov 2026)

All three tests were run on this Mac: CPU, headless, confined MCP.

**Verdict.**
- The integration **passed Tests A, B and C** as technical tests.
- It is **not declared "successful" as a production system.** That judgement, and any use on client work, belongs to the Director.
- Test C's look is a proposal, not an approved grade.

## Test A: MCP connection, composition inspection, editable keyframes

Script `scripts/test_a.py`; outputs in `sandbox/effectcraft/testA/`.

**Steps:**
1. A new project.
2. `comp.new` "SF_TestA": 960x540, 24 fps, 2 s, background #080E27.
3. `layer.newText`.
4. `add_keyframe` on opacity, 0→100 over 0–1 s, easyEase.
5. `get_property` at 0.5 s.
6. Three `render_frame` calls.
7. `history`, `undo`, `get_property`, `redo`, `get_property`.
8. `save_project` to `SF_TestA.ecproj`.
9. A confinement probe.

**Results (MEASURED):**

| Check | Result | Value |
|---|---|---|
| Every step except the probe | PASS | each ≤ 0.142 s |
| Opacity at 0.5 s | PASS | 50.0 |
| Rendered pixels | PASS | max luma 14.5 at t = 0 (background only), 130 at 0.5 s, 246 at 1.5 s |
| Undo | PASS | removed "Easy Ease" (keys became linear) |
| Redo | PASS | restored it |
| Project saved | PASS | |
| Render to `docs/` | refused, as intended | "outside the automation roots" |

## Test B: Blender footage import, compositing and export

Scripts: `sandbox/effectcraft/testB/blender_src.py` (Blender) and `scripts/test_b.py` (EffectCraft). Outputs are in `testB/out/`.

**Blender source.**
- A bevelled block (bevel 0.18, 4 segments) and a camera move: Track To constraint, 48 frames at 24 fps.
- Passes:
  - beauty PNG RGBA, straight alpha, 16 spp;
  - Mist pass as 16-bit grey PNG (start 10 m, depth 50 m) through a compositor File Output node.
- v1 was discarded and kept aside in `src_v1_bad/`: keyed Euler angles flipped the camera, so the object left frame from about f30.

**EffectCraft side.**
1. Import both sequences and interpret the beauty as straight alpha.
2. `TestB_passthrough`: the beauty over #080E27, with no effects.
3. `TestB_treatment`:
   - Curves (gentle S) + Vignette 15;
   - depth haze: a navy solid at 25% through the mist as a luma matte;
   - one title fading in over 1.0–1.5 s.
4. Render PNG, H.264 and ProRes 4444 RGBA.

**Results (MEASURED):**

| Check | Result | Value |
|---|---|---|
| Frame rate and duration | PASS | 24 fps; 48 frames = 2.0 s |
| Unexpected scaling | none | 960x540 in and out |
| Alpha, gamma (passthrough vs a NumPy straight-alpha over, all 48 frames) | PASS | mean 0.0018 levels; max 1 level; edges 0.369 |
| Frame offset | none | 0 frames matched the next source frame better |
| Premultiplied interpretation (would have been) | wrong | 47 levels off at edges |
| Blending space | display-referred | a linear-light over differs by about 10 levels on edges; documented, not a defect |
| ProRes 4444 RGBA | PASS | alpha kept, mean 0.002 levels; colour inside opaque pixels 0.013 |
| Title timing | PASS | invisible at f24 (1.0 s), luma 100 at f30, 181 from f36 |
| Treatment | restrained | mean luma +2.8 to +3.6 levels vs passthrough |
| OpenEXR (follow-up probe) | PASS | half/ZIP/RGBA auto-reads as premultiplied linear; matches the PNG path within 1 level |
| Lost transparency, incorrect colours, frame mismatches | none found | |
| Render times (CLI) | | passthrough PNG 2.3 s; treatment PNG 5.5 s; ProRes 5.6 s |

## Test C: OFFICIAL TIPSY TV restrained finishing proof

Script `scripts/tipsy_finish.py`; outputs in `sandbox/effectcraft/testC/`.

**Source.** The Proof 01 V2 lit frames (path v8, global 144–311, 960x540), imported **in place, read-only**.

**Comps.**
- `TestC_original`: the footage alone.
- `TestC_finish`: the footage plus one adjustment layer:
  - Curves: RGB `0,0 0.06,0.05 0.6,0.70 0.9,0.95 1,1`, a slight warm split (R 0.6→0.615, B 0.6→0.585);
  - Vignette 12.

Nothing else: no glow, flare, grain, text or brand element.

**Outputs.**
- `TestC_finish.mp4` (960x540);
- `TestC_side_by_side.mp4`: original | finish at normal speed, 1872x552, labels outside the picture;
- `TestC_compare_stills_f168_f264_f311.png`;
- `TestC_tipsy_finish.ecproj`;
- `testC_measures.json`.

**Results (MEASURED, means over 168 frames unless noted):**

| Check | Value |
|---|---|
| Original comp vs the Blender frames | **0.0 levels (identical)**: no gamma shift, no frame offset, 168/168 frames |
| Clipping (luma ≥ 254) | 0.0 before and after |
| Black level p1 | 12.6 → 10.6 |
| p99 | 174.5 → 193.3 |
| Contrast p95−p5 | 140.7 → 164.2 (+17%) |
| Letter-face luma (pixels > 90) | 138.2 → 157.4 |
| Warmth b\* | 1.7 → 4.2 |
| T front face at f311 | L\* 65.0 → 73.3; ΔE2000 vs the logo fill 22.7 → 16.5 (closer to warm white, not there) |
| Navy drift | ΔE2000 1.88 mean, 2.04 max |
| Temporal stability | frame-to-frame change correlates 0.9998 with the original; max ratio 1.18 (no flicker added) |
| media_inspect | PASS for finish and side by side |
| Render times | original PNG 3.8 s; finish PNG 7.0 s; finish H.264 13.3 s (168 frames) |

**OBSERVED** (stills f168, f264, f311): the faces are brighter and slightly warmer, the navy is held, and the vignette is barely noticeable. The improvement is visible, but the letters still read light warm grey. The finish cannot replace fixing the letter tone in Blender (defect D7).

## COOK evaluation

**Technical QA:**
- **A, B and C pass their measured checks.**
- The recipes rendered, and media_inspect PASSES once planned dark and hold windows are declared.
- Three recipe defects were found by measurement and fixed by re-rendering:
  - R01 clipping, 6.4% → 0.27%;
  - R01/R04 sweep units;
  - R02 wipe direction;
  - R04 layout collision.

**Motion review:**
- Only stills and measurements so far.
- No zero-context critic has reviewed the recipe MP4s or `TestC_side_by_side.mp4`. That is the next COOK step: `review_pack.py` on each.

**Brand accuracy:**
- No client logo was used in the recipes.
- Test C changes only tone. Navy ΔE ≤ 2.04 and there is no geometry change.
- The R05 swatches move ΔE 1.25–2.08 under the demo grade.

**Before/after:** `testB/out/testB_compare_f36.png`, `testC/TestC_side_by_side.mp4`, `recipes/recipes_contact.png`.

**Director checkpoint:**
- Is the Test C finish the right direction, and should the letter tone be fixed in Blender (recommended) or in finishing?
- Which recipes, if any, become approved templates?

## Recommended next integration steps
1. Attach `effectcraft-live` (new session or `/mcp`) **only if** the Director wants to watch the app, and decide whether its bridge should be confined as well. Headless stays the default.
2. Run zero-context critics on the recipe previews and Test C (`review_pack.py`). Record them with `gate.py record-critic`.
3. Build the TIPSY portal outline by tracing the selected reference. Then rebuild R06 (portal transition) and R04 (lock-up) from the traced OFFICIAL / TIPSY / TV artwork, by path, at approved positions, once the Director defines them.
4. Fix the letter tone in Blender first (D7), then re-measure what finishing still adds.
5. Prefer EXR (premultiplied, linear) for production interchange; PNG16 straight-alpha stays a tested fallback.
6. Turn recipe parameters into `.ectemplate` files only after the Director approves a recipe.
