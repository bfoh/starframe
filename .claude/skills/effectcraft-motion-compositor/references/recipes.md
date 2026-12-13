# Six EffectCraft recipes: rendered demos with measured QC

**Status of all six: demo rendered and measured. None is production-ready until the Director approves it.**
"Rendered successfully" means:
- the comp was built through the MCP;
- `project.ecproj` was saved;
- the CLI rendered both the H.264 preview and the PNG frames;
- `media_inspect` returned PASS.

Where each recipe lives:
- Builder: `scripts/build_recipes.py` (functions `r01`–`r06`). Rebuild one with `python3 scripts/build_recipes.py --only R04`.
- Outputs: `~/Desktop/STARFRAME/sandbox/effectcraft/recipes/RNN_name/`, containing:
  - `project.ecproj` (editable);
  - `commands.json` (every MCP call and its reply);
  - `preview.mp4` (24 fps, normal speed);
  - `frames/`;
  - `qc.json`;
  - `qc_media.md`.
- Contact sheet of all six: `recipes/recipes_contact.png`.

Common settings for all six:
- **Source assets:** the Test B Blender passes, read in place: `sandbox/effectcraft/testB/src/beauty/f0001-0048.png` (RGBA, straight alpha) and `src/mist/mist0001-0048.png` (16-bit depth), made by `sandbox/effectcraft/testB/blender_src.py`. Text is generic placeholder only; no client logo is used or stored.
- **Render settings:** comp 960x540, 24 fps, background #080E27. CLI: `--format h264` (yuv420p, bt709) for the preview, and `--format png --channels rgb` for the frames. CPU, headless.
- **Render times** (CLI, this Mac): 3.6–9.0 s per recipe for both outputs.

---

## R01: Cinematic metallic highlight
**Intent:** a controlled highlight travels across the modelled surface, following its alpha. No bloom.

**MCP sequence:**
1. `file.import {paths:[…/f0001.png], sequence:true, frameRate:24}`
2. `file.interpretFootage {alpha:"straight"}`
3. `comp.new`
4. `layer.addItem`
5. `add_effect ec.generate.cclightsweep {direction:-30, width:60, sweepIntensity:10, edgeIntensity:12, lightColor:[1,.88,.7]}`
6. `add_keyframe effects/#1/center [(-150,270)@0.25 s → (1110,270)@1.6 s] easyEase`

**QC (MEASURED):**

| Check | Value | Result |
|---|---|---|
| Change outside the object | 0.0 levels | PASS (the sweep stays inside the alpha) |
| Clipped share inside the object (limit 1%) | 0.27% | PASS |
| Peak lift (p99.5) | 22 levels | |
| Subject contrast vs source | 0.957 | |
| media_inspect | | PASS |

History, on the same near-white block:
- v2 (intensity 28/35): 6.4% clipped, FAIL.
- v3 (16/20): 2.7% clipped, FAIL.
- v1 keyed the centre as 0–1 values. It wants **pixels**, so the sweep only grazed a corner.

**Limitations:**
- Light Sweep is a 2D band. It does not follow surface curvature or normals; for true reflections, keep them in Blender.
- On near-white materials, any additive sweep clips quickly. Gold or darker metal leaves more headroom.

## R02: Premium typography reveal
**Intent:** a wordmark becomes visible through a timed wipe, opacity and an 8 px rise. Spacing never animates.

**MCP sequence:**
1. `layer.newText {text:"WORDMARK", size:96, tracking:120, fill:#F7F6F2, position:[480,290]}`
2. `ec.transition.linearwipe {angle:270, feather:60}`; completion 100→0 over 0.2–1.3 s
3. opacity 0→100 over 0.2–0.9 s
4. position y 298→290 over 0.2–1.4 s, easyEaseOut
5. A static twin comp is rendered at 2.49 s for comparison.

**QC (MEASURED):**

| Check | Value | Result |
|---|---|---|
| End frame vs the static reference | max 0.0 levels | PASS: lands exactly on the approved position, size and tracking |
| First frame max luma | 14.5 | background only |
| media_inspect | | PASS, with the planned dark lead-in 0–0.8 s and end hold from 1.33 s declared |

Earlier version: v1 used angle 90, which revealed the K first. It was fixed to reading order.

**Limitations:**
- Font: the default system font. A brand font must be installed and named.
- Live text is not the traced logo. A logo wordmark should come in as the traced vector or a Blender render, never retyped.

## R03: Atmospheric compositing
**Intent:** depth haze and a faint top light integrate the object without hiding it.

**MCP sequence:**
1. Beauty and mist imported.
2. Solid `DepthHaze` #1A2A5C at 22% opacity, through `layer.setTrackMatte {matte: mist, kind:"luma"}`.
3. Solid `TopLight` with `ec.generate.gradientramp` (blue-grey top → black at 60%), blend Screen, opacity 12%.

**QC (MEASURED):**

| Check | Value |
|---|---|
| Subject contrast vs source | 0.998 (the subject is not obscured) |
| Clip inside the object | 0.1% (equal to the source) |
| Background lift outside the object | 5.3 levels mean |
| media_inspect | PASS |

**Limitations:**
- The haze is a 2D luma matte from one mist pass, so there is no volumetric parallax.
- Real beams and volumes stay in Blender.
- The mist range (start 10 m, depth 50 m) must be set per shot.

## R04: Precision brand lock-up
**Intent:** emblem, wordmark, supporting line, then a final highlight. Every element ends on its exact position.

**MCP sequence:**
1. `layer.newShape {kind:"rounded", size:[240,110], stroke:#E7AF55, strokeWidth:5, position:[480,150]}`
   - scale 94→100 over 0–0.9 s;
   - opacity 0→100 over 0–0.6 s.
2. Wordmark (size 84, tracking 100, at [480,360]): linear wipe at 270° over 0.5–1.4 s.
3. Supporting line (size 24, tracking 400, at [480,425]): opacity over 1.2–1.8 s.
4. `layer.precompose` of the wordmark, then Light Sweep on the precomp, centre (150,340)→(810,340) over 1.8–2.6 s.

**QC (MEASURED):**

| Check | Value | Result |
|---|---|---|
| End values at 2.99 s (`get_property`) | Emblem (480,150), scale 100, opacity 100; Wordmark_pre (480,270) = comp centre, scale 100, opacity 100; Support (480,425), opacity 100 | exact |
| Final highlight | lifts the wordmark from 246 to 255 at 2.0–2.5 s; max 9 levels per frame | **very faint; not visible on the contact sheet** |
| media_inspect | | PASS, with the planned dark build 0–1.0 s and end hold from 1.54 s declared |

Earlier version: v1's emblem crossed the wordmark. The rendered centre was about 32 px lower than the keyed position; the layout was moved and re-measured.

**Limitations:**
- Placeholder emblem and text.
- The real lock-up must use the traced OFFICIAL TIPSY TV artwork at approved positions, which are not defined yet.
- The highlight strength is the Director's call.

## R05: Colour and contrast finishing
**Intent:** a repeatable, restrained grade on an adjustment layer that keeps highlights, shadows and brand colours.

**MCP sequence:**
1. `layer.newAdjustment`
2. `ec.color.curves {rgb:"0,0 0.2,0.18 0.8,0.82 1,1"}`
3. `ec.stylize.ccvignette {amount:12}`
4. Brand swatches (red #E82236, gold #E7AF55, white #F7F6F2, navy #101A40) are composited under the grade so the colour shift can be measured.

**QC (MEASURED):**

| Check | Value |
|---|---|
| Swatch ΔE2000 after the grade | red 2.08, gold 1.77, white 1.25, navy 1.30 (all < 2.5; red is the largest) |
| Clipping inside the object | 0% |
| Subject contrast ratio | 0.943 |
| media_inspect | PASS |

**Limitations:**
- The grade is applied in display-referred space (EffectCraft's default blending).
- Swatch hex values are placeholders until the client supplies brand colour specs.
- The pack's TIPSY colours are described in words ("warm white", "red", "gold", "deep navy"), not as numbers.

## R06: Motion-graphics transition
**Intent:** clip B opens through a rounded "portal" shape that grows from the centre, echoing the brand's frame shape. No swooshes, spins or particles.

**MCP sequence:**
1. Clip B is a precomp (gradient solid + text) made with `layer.precompose`.
2. `layer.newShape {kind:"rounded", size:[192,108]}` as the matte.
3. `layer.setTrackMatte {layer:ClipB_pre, matte:Portal, kind:"alpha"}`.
4. Portal scale 0→560% over 0.5–1.25 s, easyEase.

**QC (MEASURED):**

| Check | Value |
|---|---|
| Mean luma by frame | 53 → 64 (clip A) → 31 → 9.4 (clip B) |
| Change after the transition | 0 |
| media_inspect | PASS, with planned dark clip B 0.9–2.0 s and hold from 1.17 s declared |

**Limitations:**
- The portal is a placeholder rounded rectangle. For TIPSY it must be the traced portal outline, which is not built yet.
- The corner radius scales with the shape.
- In the demo, clip B is dark and empty.

---

## QC checklist for any recipe (run every time)
1. The editable `.ecproj` is saved under a write root, and `commands.json` logs every call.
2. The CLI renders the preview, and `media_inspect` gives PASS. Planned dark and hold windows must be declared, never silently allowed.
3. Look at the rendered frames (contact sheet) and the MP4 at 24 fps (`review_pack.py` for critics).
4. Measure what the recipe claims:
   - change outside the subject;
   - clip share inside (≤ 1%);
   - subject contrast (≥ 0.9 unless intended);
   - end-frame exactness;
   - brand swatch ΔE2000 (< 3);
   - timing of keyed events in the pixels.
5. Brand: no client logo retyped or regenerated; approved artwork by path only.
6. Record limitations. Nothing is called production-ready without the Director.
