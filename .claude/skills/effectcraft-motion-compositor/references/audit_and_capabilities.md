# EffectCraft: connection audit and installed-version capability report (21 Nov 2026)

## Installation (MEASURED on this Mac)

| Item | Value |
|---|---|
| App | `/Applications/EffectCraft.app`, bundle `ai.storyteller.effectcraft`, version 0.24.1 |
| CLI | `~/EffectCraftCLI/effectcraft-cli`, which reports `effectcraft-cli 0.24.1` |
| Licence (NOTICE) | MIT or Apache 2.0 at the user's option. ArtCraft name and logos are trademarks. Bundled fonts and third-party material are under their own licences (ATTRIBUTION.md) |
| Self-description (`get_state`) | "≈91% feature breadth and ≈45% ready for real work (estimated parity with After Effects 2026 26.5, **stage alpha**)" |
| Engine | 763 commands; 308 effects (280 with GPU kernels); expressions yes; scripting yes; import yes |
| Export formats | H264, HEVC, AV1, ProRes, Uncompressed, WebM, PNG/JPEG/TIFF/EXR/TGA sequences, GIF, WAV, AIFF |
| GPU | headless `gpu: false`: "renders on the CPU unless started with --gpu". All STARFRAME tests ran on the CPU |
| Telemetry | Not audited (no network monitoring was done). Nothing in `get_state` mentions it |

## MCP connections

| Connection | How | Status in this session |
|---|---|---|
| `effectcraft-live` (user scope, `~/.claude.json`) | stdio: `effectcraft-cli mcp --bridge 9877`, talking to the running app's bridge on 127.0.0.1:9877 (app listening, PID seen 35387) | **Configured but not attached to this Claude Code session**: no `mcp__effectcraft*` tools are loaded. It needs a new session or `/mcp`. It drives the live UI, so changes would happen in the user's open app |
| Headless "effectcraft" (title "EffectCraft (headless)", protocol 2025-06-18) | STARFRAME's own stdio client `scripts/mcp_client.py`, which spawns `effectcraft-cli mcp` with `--automation-read-root STARFRAME` and write roots `STARFRAME/sandbox` and `STARFRAME/productions` | **Working**: Tests A, B and C, the six recipes and the EXR probe all used it |

**MCP tools (27):**
- discovery: `list_commands`, `describe_command`, `command_list`, `doc_inspect`;
- execution: `execute_command`, `command_run`, `command_batch`, `batch`;
- scripting: `run_script`, `script_ui`;
- project, comp and layer access: `get_project`, `get_comp`, `get_layer`, `get_property`, `set_property`, `add_keyframe`, `add_effect`, `list_effects`, `list_fonts`, `get_state`;
- rendering: `render_frame`, `render_preview`;
- files and history: `open_project`, `save_project`, `undo`, `redo`, `history`.

`run_script` and `script_ui` are refused under confinement (by design; see the safety rules).

## Capability verdicts (what was actually exercised)

| Capability | Verdict | Evidence |
|---|---|---|
| Inspect project, comps, layers, properties | WORKS | Test A, recipes (`get_project`, `get_comp`, `get_layer`, `get_property`) |
| Text layers, shape layers, solids, adjustment layers | WORKS | R02, R04, R05, R06 |
| Keyframes with easing (linear, easyEase, easyEaseOut) | WORKS | Test A: 50.0 at mid-point; the R02 end frame matches the static reference exactly |
| Effects: Curves, Vignette, Light Sweep, Linear Wipe, Gradient Ramp | WORKS | recipes |
| Track mattes (luma, alpha), blend modes, precompose | WORKS | R03, R06, R04 |
| Import PNG sequence with straight alpha | WORKS | Test B: max 1 level vs a NumPy reference |
| Import 16-bit grey PNG (mist) as a matte | WORKS | Test B, R03 |
| Import OpenEXR (half, ZIP, RGBA) | WORKS | `testB/exr_probe`: auto-interpreted as premultiplied linear and matches the PNG passthrough (mean 0.0, max 1 level, edges 0.006). Forcing straight gives 10.9 levels of edge error |
| Render PNG / H.264 / ProRes 4444 RGBA via CLI | WORKS | Test B, recipes, Test C |
| `render_frame` previews | WORKS | Test A, probes |
| Save and reopen `.ecproj`; undo and redo | WORKS | Test A |
| Confinement (read/write roots) | WORKS | a write to `docs/` was refused: "outside the automation roots" |
| Scripts (`run_script`) | NOT USED | disabled by confinement; not needed |
| Live UI bridge (`effectcraft-live`) | NOT TESTED | not attached to this session |
| GPU rendering | NOT TESTED | headless CPU only |
| 3D layers, cameras, templates (`.ectemplate`), audio | NOT TESTED | out of scope; 3D stays in Blender |

## Known behaviours to respect
- Blending is in **display-referred** space. A linear-light "over" would differ by about 10 levels on soft edges.
- Effect units differ. Light Sweep `center` is in layer pixels.
- `file.import` of a single still defaults to 30 fps. Always pass `frameRate:24` for sequences.
- `layer.precompose` moves layers into the new comp, so address the precomp afterwards.
