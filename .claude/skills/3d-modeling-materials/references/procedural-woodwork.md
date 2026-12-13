# Procedural woodwork: grain-aligned boards, cladding, frame-and-panel, rafters

This recipe builds architectural woodwork from individual bevelled boards. Each board gets object-space grain that runs along its length, plus seeded jitter in size, angle and texture offset.
The order of work is: get the grain direction right on one board, then build assemblies from boards, then check them with `mesh_integrity` and a lookdev still.
The wood colours and joinery proportions in the script are practice values, not measured references.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026)
> - The grain looked inverted, running across the boards, until two settings were changed: Wave texture `rings_direction='Z'` and Mapping scale `(4, 4, 0.2)` (`woodwork.py:39,47`).
> - Nothing else about the woodwork has been measured yet: there is no light_qc run, no timing and no integrity report for the boards.

Scripts: `${CLAUDE_SKILL_DIR}/scripts/woodwork.py` (imports `starframe.bl`), and the example `${CLAUDE_SKILL_DIR}/examples/demo_woodwork.py`. The example also uses `cinematography/scripts/camera_rigs.py`.

---

## 1. Wood shader with the grain along the board

**Principle.**
- The grain is concentric rings around the board's long axis. On the long faces they show as lines running along the board; on the end faces they show as rings (end grain).
- The texture uses Object coordinates, so it rotates with each board.
- Wave `rings_direction='Z'` puts the rings around local Z. Mapping scale `(4, 4, 0.2)` slows the pattern along Z by a factor of 20, which gives long streaks.
- Every board is built with its long side on local Z (§2), so the grain follows the board whatever its final orientation.
- These settings are what fixed the inverted grain measured above.

**When to use.** Any timber surface: planks, joinery, beams, furniture.

**Steps.**
```python
import woodwork as W
wood = W.wood_material("Wood")                                   # light boards
dark = W.wood_material("WoodDark", base=(0.17, 0.09, 0.045), dark=(0.06, 0.03, 0.015))  # demo_woodwork.py:28-29
```
`wood_material(name="Wood", base=(0.32, 0.18, 0.09), dark=(0.13, 0.065, 0.03), ring_scale=3.0, roughness=0.55)` builds this node graph (`woodwork.py:27-81`):
1. **Coordinates.** TexCoord Object, plus Object Info Random × 37 added as a per-object offset (so no two boards repeat), into a Mapping with scale (4, 4, 0.2).
2. **Grain.** Wave `RINGS` around Z, with Scale `ring_scale`, Distortion 6 and Detail 3.
3. **Colour.** The Wave Fac drives a ColorRamp from `dark` at 0.25 to `base` at 0.75. That colour is multiplied by a Noise texture (Scale 18) at factor 0.25, using `ShaderNodeMixRGB`, then fed to Base Color.
4. **Roughness.** The Wave Fac is mapped to `roughness−0.1 … roughness+0.15`.
5. **Relief.** The Wave Fac feeds a Bump node (Strength 0.08) connected to Normal.

Sockets are set through `bl._bsdf_input`, which maps 3.6 socket names to their 4.x equivalents.

**Common mistakes.**
- **Grain across the board.** This happens when the board is modelled long on X or Y and the material expects Z (the measured inversion), or when Generated or UV coordinates are used for a material written for Object space.
- **Scaling the board object instead of building it at size.** Object coordinates stretch with object scale, so the grain stretches too (derived). GEO-SCALE warns about it.
- **Colour variation between boards** *(fixed 20 Nov)*. `wood_material()` originally randomised only the texture offset, although its docstring promised tone variation. It now drives a Hue/Saturation/Value node from Object Info Random: value ×0.88–1.12, hue 0.485–0.515 (the amounts are a practice choice, unsourced). Tested: `tests/blender_test_geometry.py` checks the node exists; whether it reads as natural timber is the Director's call.
- **Porting to 4.5.** The Bump/displacement node's default distance changed in 4.5 (R11). `wood_material` now sets Distance = 1.0 explicitly (the 3.6 default) *(fixed 20 Nov)*; R11 says importers "may need to set it back to 1.0". `ShaderNodeMixRGB` behaviour in 4.x has no entry in SOURCES.md, so check it before relying on it.
- **Treating the colour values as references.** `base` and `dark` are practice values (practice note, unsourced). SOURCES.md has no measured albedo for wood.

**How to test.**
- No automated check exists for grain direction.
- Render a lookdev still of three boards built long on X, Y and Z: `bl.set_stage("lookdev")` at 960×540, 96 spp.
- Confirm by eye that the grain runs along each one and that the end faces show rings.

**References.**
- SOURCES.md has no entry for the Wave or Noise texture nodes. The behaviour above is what the script does in 3.6, as measured.
- M10 Principled BSDF (3.6 socket names), https://docs.blender.org/manual/en/3.6/render/shader_nodes/shader/principled.html.
- R11 4.5 Python API (bump distance), https://developer.blender.org/docs/release_notes/4.5/python_api/.

**Needs Director approval.** Species, tone, wear and age. A human must judge whether the timber reads as real, hand-worked wood rather than "artificial", in a lookdev still and again at speed.

---

## 2. Boards

**Principle.** Real joinery is made of separate boards with eased edges and small gaps. A single box with a wood texture reads as a block. A bevel on every board edge catches light; this is the same highlight logic as for metal, but softer.

**When to use.** As the unit for every woodwork assembly.

**Steps.**
`board(name, size, location, rot_deg=(0, 0, 0), bevel=0.004, mat=None, coll=None)` (`woodwork.py:84-102`) works like this:
1. It finds the longest of `size = (x, y, z)` in metres.
2. It builds the box with that length on local Z.
3. It rotates the box back onto its axis: about Y by 90° for X-long boards, about X by 90° for Y-long boards.
4. It adds `rot_deg` (in degrees) to the Euler angles.
5. It adds a Bevel modifier: width 4 mm, 2 segments, `limit_method='ANGLE'`.

**Common mistakes.**
- Expecting to choose the grain direction: it always follows the longest side (the unused `grain_axis` argument was removed on 20 Nov).
- Assuming the Bevel's angle limit is set. The angle is left at the modifier default, and M1 does not state that default. Whether the boards pass GEO-BEVEL-HIGHLIGHT has not been measured.
- Using large compound `rot_deg` values. They are added to the base Euler, which is fine for jitter of about a degree; for large re-orientations, rotate the parent instead (practice note, unsourced).

**How to test.** Run `mesh_integrity` on a sample of boards. They are closed boxes, so use the closed rules:
```
blender36 -b OUT/scene.blend --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/scripts/mesh_integrity.py -- --objects WallL_plank00,Door_stileL,Roof_r0L --out OUT/qc_wood
```

**References.** M1 Bevel, https://docs.blender.org/manual/en/3.6/modeling/modifiers/generate/bevel.html (3.6).

**Needs Director approval.** Edge softness and gap width, as seen at the shot's distance.

---

## 3. Plank cladding

**Principle.** Irregularity at the scale of a millimetre and a fraction of a degree reads as hand-built. Exact repetition reads as procedural. All randomness is seeded, so a rebuild is identical (`woodwork.py:10`).

**When to use.** Walls, floors and fences of vertical or horizontal boards.

**Steps.**
`plank_wall(prefix, width=3.0, height=2.4, plank_w=0.16, thick=0.025, gap=0.003, origin=(0, 0, 0), seed=1, mat=None, coll=None)` (`woodwork.py:105-121`):
- Places planks along +X from `origin`, facing −Y.
- Jitters each plank's width by ×0.85–1.15 and its height by ×0.985–1.0.
- Tilts each plank by ±0.6° about Y.
- Subtracts a 3 mm gap from each plank's width.
- Trims the last plank to fit the wall width.

Example: `W.plank_wall("WallL", width=1.6, height=2.4, origin=(-2.4, 0.6, 0), mat=wood, seed=11)` (`demo_woodwork.py:30`).

**Common mistakes.**
- Giving two walls the same `seed`, which gives them identical jitter. The demo uses 11 and 12.
- Forgetting `coll`: without it the planks go to the scene collection (`coll` was unused until 20 Nov; it now moves each board into the given collection).

**How to test.** Use the `mesh_integrity` sample above. Check also that the jitter is invisible as a pattern in a wide still (human).

**Needs Director approval.** Whether the wall reads as built by hand, and the plank width for the culture and period of the set.

---

## 4. Frame-and-panel (doors, wainscot)

**Principle.** A frame of stiles (vertical) and rails (horizontal) holds panels set back from it. The step between frame and panel is what makes a door read as joinery rather than a flat slab.

**When to use.** Doors, shutters, wainscot and cabinet fronts.

**Steps.**
`frame_and_panel(prefix, width=1.0, height=2.0, stile=0.11, rail=0.12, thick=0.04, panel_depth=0.012, cols=2, rows=3, origin=(0, 0, 0), mat=None, seed=3)` (`woodwork.py:124-155`) builds:
- Two full-height stiles.
- `rows+1` rails. The bottom rail is 1.6× `rail`; the others are `rail`.
- Mullions 0.8× `rail` wide between the columns.
- Panels of `(pw−4 mm) × (panel_h−4 mm)`, 0.6× `thick` thick, set back by `panel_depth` (+Y, away from a −Y viewer), with a wide 12 mm bevel that reads as a raised field.

Example: `W.frame_and_panel("Door", width=0.95, height=2.05, origin=(-0.8, 0.6, 0), mat=dark)` (`demo_woodwork.py:31`).

**Common mistakes.**
- Assuming the proportions are sourced. "Rails a touch wider than stiles, bottom rail widest" is a practice note (unsourced).
- Expecting large jitter from `seed`: it only sets each panel 0–1.5 mm back, as hand-fitted panels sit (added 20 Nov; before that `seed` was unused).
- Making `panel_depth` too small for the shot distance. Check the setback in pixels with the formula in `metal-emblem-modeling.md` §5.

**How to test.** Run `mesh_integrity` on the stiles, rails and panels. Check in a raking-light still that the panel setback reads.

**Needs Director approval.** Door design and proportions, which are part of the set design.

---

## 5. Rafters and ridge

**Principle.** An exposed roof skeleton gives interiors scale and rhythm, and it gives the camera parallax as it moves.

**When to use.** Gable roofs, hut interiors and any shot looking up into a roof.

**Steps.**
`rafters(prefix, span=3.0, rise=1.2, count=6, spacing=0.6, size=(0.06, 0.14), origin=(0, 0, 2.4), mat=None, seed=5)` (`woodwork.py:158-176`):
- Builds `count` rafter pairs spaced along +Y.
- Each rafter is built by `rafter()` with **plumb cuts**: both ends are vertical, the top end flush against the ridge's side face, the bottom end on the wall line. It is pitched at `atan(rise/(span/2))`, and rolled by ±0.3° about its own axis. Its local Z runs along the rafter, so the grain follows it.
- A ridge beam runs along the apex. It is 1.2× the rafter thickness wide, 1.3× the rafter depth deep, and `spacing·(count−1)+0.3` long.

Example: `W.rafters("Roof", span=4.4, rise=1.3, count=5, spacing=0.55, origin=(-0.4, -0.6, 2.4), mat=dark)` (`demo_woodwork.py:33`).

**Common mistakes.** Square-cut rafter ends. Until 20 Nov the rafters ran to the ridge centreline and passed into the ridge beam and each other. Merely shortening a square-cut rafter leaves a wedge gap of about depth·sin(pitch) at the joint: **measured 71 mm** on the 30° demo roof (`tests/blender_test_geometry.py`, run 20 Nov). Real rafters are plumb-cut to sit flush on the ridge; `rafter()` now does that. `mesh_integrity` cannot see joints, because it checks each object alone.

**How to test.** `tests/blender_test_geometry.py` checks that no rafter vertex lies inside the ridge, that the joint gap is ≤ 3 mm (measured: flush), and that every rafter is a clean closed solid. Still inspect the joint by eye in any close-up still.

**Needs Director approval.** Roof form and construction, which can be culturally specific. HOME MADE's procedural hut (`first_light/scene/world.py`) is "culturally specific; needs cultural review" before reuse (`audit/HOMEMADE_AUDIT.md:591`).

---

## 6. The demo

**Run:**
```
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_woodwork.py -- --out OUT [--render 1 --stage motion]
```
The scene has two plank walls (seeds 11 and 12), a door, five rafter pairs with a ridge, an earth floor, a warm key (260 W), a bounce (60 W) and a sky fill (40 W). The camera does a 2 s cruise push-in with `camera_rigs.dolly_track`.
- Without `--render`, it builds the scene, exports `track.json` and saves `scene.blend` in seconds.
- With `--render 1`, it renders through `bl.render_frames` and writes `OUT/frames/render_log.json`. Summarise the timing with `python3 ${CLAUDE_SKILL_DIR}/../film-quality-production/scripts/render_bench.py summarize OUT/frames/render_log.json`.

**Context.** The HOME MADE Director's "the whole scene looks artificial and unreal" (`audit/HOMEMADE_AUDIT.md:86`) was said about a deliberately stylised paper-theatre animatic (`:116`), not about woodwork. The per-board variation here is a design response to that general note, not a measured fix. Its effect is unproven until the Director has seen it.

**Needs Director approval.** Whether the set reads as a real, hand-built place at normal speed. AI critic scores never count as approval.
