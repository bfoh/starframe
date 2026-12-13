# Blender → EffectCraft pipeline, tool responsibilities, safety rules

## Pipeline (tested in Test B and Test C)

**Blender (Cycles CPU, headless, nice 19)**
- **Beauty:** PNG RGBA with film transparent. This is straight alpha in Blender's PNG output. EXR (half, ZIP) also works and is read as premultiplied linear.
- **Depth:** View Layer Mist pass → compositor File Output, 16-bit BW PNG. Set the mist start and depth for the shot.
- **Camera:** aim with a Track To constraint (or a quaternion `make_compatible`), never with two independent `to_euler()` keys.
- **Proofs** are opaque frames (`frames/f%04d.png`, global frame numbers). Import them with the first frame's file and `sequence:true, frameRate:24`.

**EffectCraft (confined MCP, `scripts/mcp_client.py`)**
1. `file.import`, then `file.interpretFootage {alpha:"straight"}` for PNG RGBA. Leave EXR on auto (premultiplied).
2. `comp.new`: same size and fps as the source; background = the brand navy when compositing over.
3. `layer.addItem` for the footage, then treatment layers and the graphic layers.
4. `save_project` to `<run>/name.ecproj`.
5. CLI render: PNG frames for measuring, H.264 for review, ProRes 4444 RGBA or EXR when alpha must survive.

**Checks after every round trip**
- An identity comp: footage alone vs the source frames, mean ≤ 0.01 levels. It was 0.0 for TIPSY and 0.0018 for Test B.
- Frame count, fps and size (`media_inspect`), and no frame offset.
- Edges vs a NumPy straight-alpha over (straight-alpha sources).

## Who does what

| Tool | Responsibilities | Never |
|---|---|---|
| Blender | Genuine 3D objects and letters, camera rigs, object and camera animation, sculptural modelling, PBR materials, lighting and reflections, geometry-true transformations | |
| EffectCraft | Motion-graphics comps, precise 2D typography animation, graphic keyframes and easing, subtle optical treatments (sweeps, haze, vignette), highlight compositing, colour finishing, masked and layered transitions, brand lock-up animation, approved templates | Rebuild a Blender 3D move as flat layers; fake the TIPSY perspective reveal; retype or redraw a client logo |
| FFmpeg / editorial | Shot sequencing, media inspection, timing checks, audio sync, delivery encodes, side-by-side compares | |
| COOK | Technical QA, motion review at normal speed (review packs + zero-context critics), brand accuracy, before/after comparisons, evidence, Director checkpoints (`gate.py`) | Approve anything. Only the Director approves |

Rule: use the tool best suited to the task. EffectCraft does not replace any Blender system automatically.

## Safety rules (Phase 7)
1. **Separate project copy.** Each test or recipe gets its own new project (`open_project {new:true}`) and its own folder under `sandbox/effectcraft/` or `productions/<prod>/`.
2. **Source footage read-only.** Import by absolute path; never render into `stages/` or a client folder. Client projects `~/Desktop/starboy` and `~/Desktop/homemade` are outside the read root.
3. **Record file locations.** Each run writes `commands.json` with every call, its arguments and its reply.
4. **Explicit output names**, with a version in the folder name (`_R01_v2_intensity28`). Never overwrite an approved render; keep rejected versions aside (`out_v1_bad/`).
5. **Save editable compositions** (`.ecproj`) before rendering.
6. **Inspect before executing.** Run `describe_command` / `list_effects` before any unfamiliar command or effect, because units differ (Light Sweep uses pixels).
7. **Undo and recovery.** Use `history`/`undo`/`redo` in session and saved `.ecproj` files between sessions.
8. **Short previews first.** Use `render_frame` stills, then a 2 s comp, then the full length.
9. **Confinement on.** Read root = STARFRAME; write roots = `STARFRAME/sandbox` and `STARFRAME/productions`.
   - Reviewed trade-off: confinement refuses `run_script`/`script_ui`. Accepted, because engine commands cover the work.
   - The `effectcraft-live` bridge config has no roots; review it before attaching.
10. **No third-party scripts or plugins.** No paid services, purchases or plugin installs without the Director's approval.
11. **Restraint.** No effect is used "because it exists". Every treatment must state what it improves, and that must be measured.
