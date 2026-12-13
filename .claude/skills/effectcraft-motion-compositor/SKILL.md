---
name: effectcraft-motion-compositor
description: Drive EffectCraft 0.24 (the After Effects-style compositor installed at ~/EffectCraftCLI) from STARFRAME through its MCP server or CLI - inspect projects, comps and layers, build text/shape layers, keyframes and effects, import Blender renders (straight-alpha PNG sequences, depth/mist passes), composite, render previews and deliveries, save editable .ecproj files - and prove every result with measured checks at normal speed. Use for motion-graphics typography, brand lock-ups, restrained optical finishing, masked transitions and compositing over Blender footage. Not for 3D geometry, cameras or lighting (Blender) and never as a way to fake a 3D reveal with flat tricks.
---

# EffectCraft motion compositor (STARFRAME)

EffectCraft 0.24.1, headless MCP server "effectcraft" (title "EffectCraft (headless)", protocol 2025-06-18),
27 tools, 763 engine commands, 308 effects. Everything below was run on this machine on 21 Nov 2026;
the evidence is in `sandbox/effectcraft/` (audit, testA, testB, recipes, testC). Nothing here is
"production-ready": a recipe is a **rendered demo** with measured QC until the Director approves its use.

## Division of labour (do not blur it)
| Tool | Owns |
|---|---|
| Blender | real 3D objects, letters, cameras, animation, materials, light, reflections, geometry-true transformations |
| EffectCraft | 2D typography animation, graphic layers and easing, restrained optical treatments (sweeps, haze, grade), masked transitions, brand lock-ups, approved templates |
| FFmpeg / editorial | sequencing, media inspection (`media_inspect.py`), timing, audio sync, delivery encodes |
| COOK / film-qc | technical QC, motion review at normal speed, brand accuracy, before/after, evidence, Director checkpoints |
Never rebuild a Blender 3D move as flat layers in EffectCraft. Never add an effect because it exists.

## 1. Connect
- Preferred in this repo: the stdio client `scripts/mcp_client.py`, which starts
  `~/EffectCraftCLI/effectcraft-cli mcp` **confined**: `--automation-read-root STARFRAME`,
  `--automation-write-root STARFRAME/sandbox` and `.../productions`. Writes elsewhere are refused
  (Test A: a render to `docs/` returned "outside the automation roots"). Confinement also **refuses
  scripts** (`run_script`, `script`) - by design; use engine commands.
- `effectcraft-live` (bridge to the running app, port 9877, drives the UI) is configured in `~/.claude.json`
  but is only available to a Claude Code session started after it was added (`/mcp` to check). Use it
  only when the Director wants to watch changes in the app; headless is the default.
- Headless renders on the **CPU** (`get_state`: "headless: renders on the CPU unless started with --gpu").
```
python3 scripts/mcp_client.py list --out tools.json            # tool schemas
python3 scripts/mcp_client.py call get_state '{}'
python3 scripts/mcp_client.py steps steps.json --out replies.json   # one session, many calls
```
In Python: `from mcp_client import Mcp, text_of; m = Mcp(); r = m.call("get_project", {}); m.close()`.
One `Mcp()` = one in-memory project: everything not saved with `save_project` is lost at `close()`.

## 2-3. Inspect project, comps, layers
`get_project` (items, active comp, renderer), `get_comp {comp?}` (layers with ids, switches, track
mattes), `get_layer {layer, depth?, flat?}` (full property tree with `path`s), `get_property {layer, path,
time}`, `describe_command {command}` (always before an unfamiliar command), `command_list {filter, compact}`,
`list_effects {filter}` (params, defaults, enum options). Layers are addressed by id, `"#n"` (1 = top) or name.

## 4. Text and shape layers
```
execute_command layer.newText  {text, name, position:[x,y], size, fill:"#F7F6F2", tracking, font?}
execute_command layer.newShape {kind:"rounded"|"rect"|"ellipse", name, size:[w,h], fill|null, stroke, strokeWidth, position}
execute_command layer.newSolid {name, color, width, height}   (needs an open comp)
execute_command comp.new {name, width, height, frameRate, duration, background:"#080E27", open:true}
```
Measured: a rounded shape at position y=200, size 300x150 rendered centred at ~232 px - check layout in a
rendered frame, never assume anchors (R04 v1 collision).

## 5. Keyframes and interpolation
`add_keyframe {layer, path, interpolation: linear|bezier|hold|easyEase|easyEaseIn|easyEaseOut, keys:[{time,value}]}`;
`set_property {layer, path, value | expression, time?}`. Paths: `transform/opacity`, `transform/position`,
`transform/scale`, `effects/#1/<param>`, `text/sourceText`. Test A: opacity 0->100 over 1 s with easyEase
read 50.0 at 0.5 s; the render at 0.5 s composited at 50 % (max luma 130 vs 246 at full).
Undo granularity: one `add_keyframe` with interpolation = 3 undo steps (two keys + "Easy Ease").

## 6. Effects
`add_effect {layer, effect: id or name, values:{param: value}}`. Read `list_effects` first: **units differ by
effect.** `ec.generate.cclightsweep` `center` is in LAYER PIXELS (probe: [480,270] = mid-frame; [0.5,0.5]
= top-left corner) - R01/R04 v1 keyed normalised values and the sweep missed. `ec.transition.linearwipe`
angle 270 reveals left to right (90 reveals the last letter first). To use comp-pixel coordinates on a
text layer, `layer.precompose {layers, name, mode:"move"}` and put the effect on the comp-size precomp.

## 7. Import Blender renders
```
execute_command file.import {paths:[".../beauty/f0001.png"], sequence:true, frameRate:24}   -> {"items":[id]}
execute_command file.interpretFootage {item:id, alpha:"straight"}     # Blender PNG RGBA = straight alpha
execute_command layer.addItem {item:id}
```
Test B (48 frames, 960x540): fps 24 and duration 2.0 s detected; passthrough over #080E27 vs a NumPy
straight-alpha "over" in display space: mean 0.0018 levels, max 1 level, edges 0.37 levels, no frame offset.
Blending is in **display-referred (sRGB-encoded) space**; a linear-light over differs by ~10 levels on
edges. Depth: Blender's Mist pass as 16-bit grey PNG works as a **luma track matte**
(`layer.setTrackMatte {layer, matte, kind:"luma"}`). OpenEXR (half, ZIP, RGBA from Blender) imports and is
auto-read as premultiplied linear: it matched the PNG path within 1 level (`testB/exr_probe`); do NOT force
"straight" on EXR (10.9 levels of edge error). A still imports at 30 fps by default: pass `frameRate:24`.

## 8. Compositing sequences
Stack bottom-up: footage, matte sources, treatments (solids/adjustment layers with track mattes or blend
modes `layer.setBlendMode {layers, mode:"Screen"}`), graphics on top. Keep each recipe in its own comp;
precompose groups that need comp-space effects. Templates: `scripts/build_recipes.py` (functions r01-r06).

## 9. Preview frames
`render_frame {comp?, time, inline:false, max_side:0, path}` (write under a write root; `transparent:true`
keeps alpha). Look at every preview you claim.

## 10. Render outputs (CLI, outside the MCP)
```
effectcraft-cli --project P.ecproj render --comp NAME --out OUT.mp4 --format h264
effectcraft-cli --project P.ecproj render --comp NAME --out frames/NAME.png --format png --channels rgb   # NAME_00000.png ...
effectcraft-cli --project P.ecproj render --comp NAME --out OUT.mov --format prores --prores 4444 --channels rgba
```
Measured: H.264 = yuv420p, bt709, tv range, 24 fps; ProRes 4444 RGBA keeps alpha (mean error 0.002
levels). 48 frames 960x540 rendered in 2-6 s on CPU. Always `media_inspect.py` the result.

## 11. Save and recover
`save_project {path}` (Save As, under a write root) after every build; `open_project {path}` to reopen;
`history`, `undo`, `redo` (Test A: undo removed the Easy Ease, redo restored it). Never overwrite an
approved file: new name per version. Projects reference footage by absolute path - keep sources in place.

## 12. Evaluate at normal speed
Claude cannot watch video. Render the MP4 at 24 fps, then `review_pack.py OUT.mp4 --out DIR` (every-frame
strips, onion, motion graph, CRITIC_BRIEF) and send zero-context critics the strips; the Director judges the
MP4. Measure what can be measured (see each recipe's `qc.json`): change outside the subject, clipping,
end-frame exactness, brand-swatch dE2000, timing of keyed events in the pixels.

## Safety rules (Phase 7)
Separate project copy per test; source footage read-only (import by path, never write into `stages/`);
record every path in the recipe's `commands.json`; explicit output names, never overwrite approved renders;
save the editable `.ecproj`; `describe_command` before an unfamiliar command; keep `history`/undo; short
previews first; confined roots on (they disable scripting - accepted); no third-party scripts or plugins;
no paid services. The client logo never goes into this skill folder - productions reference it by path.

## Failure modes seen (and the fix)
| Symptom | Cause (VERIFIED by re-render) | Fix |
|---|---|---|
| sweep only grazes a corner | Light Sweep center keyed 0-1, it wants pixels | key pixel values; precompose for text |
| word revealed last letter first | linear wipe angle 90 | angle 270 |
| emblem overlaps wordmark | assumed anchor; rendered centre 32 px lower | read the rendered frame, move layout |
| `get_property` "no layer" after precompose | the layer moved into the precomp | address the precomp layer |
| render to docs/ refused | confinement (expected) | write under sandbox/ or productions/ |
| object leaves frame mid-shot (Test B v1) | Blender camera keyed with two `to_euler()` results (angle wrap) | Track To constraint; check alpha coverage per frame |
| highlight clips on white surfaces (R01 v2: 6.4 % of object px >= 254, v3 2.7 %) | additive sweep on near-white | intensity 10 / edge 12 gave 0.27 % with a 22-level lift; QC limit 1 % |
| media_inspect FAIL on a reveal or end hold | planned dark lead-in / hold reads as black / freeze | declare the planned windows (`--allow-black 0-0.8 --allow-freeze 1.33-2.5`), never silently |

## Files
`scripts/mcp_client.py` client - `scripts/test_a.py` Test A - `scripts/test_b.py` Test B build -
`scripts/build_recipes.py` six recipes (build, render, QC) - `scripts/tipsy_finish.py` Test C.
References: `audit_and_capabilities.md` (connection audit, installed-version capability report),
`command_reference.md` (every call tested here), `recipes.md` (six recipe cards: project, assets, MCP
commands, preview, render settings, QC, limitations), `pipeline_roles_safety.md` (Blender->EffectCraft
pipeline, tool responsibilities, Phase 7 safety rules), `validation_tests.md` (Tests A/B/C, COOK evaluation,
next steps). `templates/` recipe parameters and a steps template - `examples/` a runnable steps file -
`tests/run_tests.sh` re-runs Test A, the recipes and their QC (about 1 min).
