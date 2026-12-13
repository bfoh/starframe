# Command reference: calls exercised in STARFRAME (EffectCraft 0.24.1, headless MCP)

Each line was run in a test, recipe or probe on 21 Nov 2026 and returned without error, unless marked.
Replies are logged in the run's `commands.json` / `*_log.json`. For anything else: `describe_command` first.

## MCP tools
| Tool | Arguments used | Notes |
|---|---|---|
| `open_project` | `{new:true}` / `{path}` | one in-memory project per server session |
| `save_project` | `{path}` (under a write root) | Save As; refused outside the roots |
| `get_state` | `{}` | app version, commands, effects, GPU flag |
| `get_project` | `{}` | items with id, name, type, size, missing |
| `get_comp` | `{comp?}` | layers with ids and names |
| `get_layer` | `{layer, depth?, flat?}` | property tree with paths |
| `get_property` | `{layer, path, time}` | e.g. `transform/opacity` -> `{"value":50.0}` |
| `set_property` | `{layer, path, value}` | static value; `expression` also accepted |
| `add_keyframe` | `{layer, path, interpolation, keys:[{time,value}]}` | interpolation: linear, easyEase, easyEaseOut (also easyEaseIn, bezier, hold) |
| `add_effect` | `{layer, effect, values}` | returns the param paths `effects/#n/<param>` |
| `list_effects` | `{filter}` / `{compact:true}` | params, defaults, enum options |
| `command_list` / `describe_command` | `{compact:true}` / `{command}` | discovery |
| `list_fonts` | `{}` | installed fonts |
| `render_frame` | `{comp?, time, inline:false, max_side:0, path}` | preview still; `transparent:true` for alpha |
| `history` / `undo` / `redo` | `{}` | one add_keyframe with easing = 3 history steps |
| `run_script` | - | refused under confinement (by design) |

## Engine commands (`execute_command {command, params}`)
| Command | Params used |
|---|---|
| `comp.new` | `name, width, height, frameRate, duration, background:"#RRGGBB", open:true` |
| `file.import` | `paths:[first file], sequence:true|false, frameRate:24` -> `{"items":[id]}` |
| `file.interpretFootage` | `item, alpha:"straight"|"premultiplied"` |
| `layer.addItem` | `item` |
| `layer.newText` | `text, name, position:[x,y], size, fill, tracking` |
| `layer.newShape` | `kind:"rounded"|"rect"|"ellipse", name, size:[w,h], fill|null, stroke, strokeWidth, position` |
| `layer.newSolid` | `name, color, width, height` |
| `layer.newAdjustment` | - (new top layer) |
| `layer.setTrackMatte` | `layer, matte (id or name), kind:"luma"|"alpha"` |
| `layer.setBlendMode` | `layers:[names], mode:"Screen"` |
| `layer.precompose` | `layers:[names], name, mode:"move"` |

## Effects used (ids)
`ec.color.curves` (`rgb`, `red`, `green`, `blue` as "x,y x,y ..." strings) - `ec.stylize.ccvignette` (`amount`) -
`ec.generate.cclightsweep` (`center` in PIXELS, `direction`, `width`, `sweepIntensity`, `edgeIntensity`,
`lightColor`, `shape` 0 linear / 1 smooth / 2 sharp) - `ec.transition.linearwipe` (`completion` %, `angle`
270 = left-to-right reveal, `feather`) - `ec.generate.gradientramp` (`start`, `end` 0-1, `startColor`, `endColor`).

## CLI (outside the MCP)
```
effectcraft-cli --project P.ecproj render --comp C --out F.mp4 --format h264
effectcraft-cli --project P.ecproj render --comp C --out dir/C.png --format png --channels rgb   # C_00000.png ...
effectcraft-cli --project P.ecproj render --comp C --out F.mov --format prores --prores 4444 --channels rgba
effectcraft-cli mcp [--automation-read-root R] [--automation-write-root W ...]   # what mcp_client.py starts
```
