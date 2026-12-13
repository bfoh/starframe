# Metal and gold lighting: large soft sources and strips, not point lights

Polished metal has no diffuse shading: each pixel shows what the surface reflects. Light it with large soft sources for broad gradients and thin strip lights for highlight lines along the bevels, against a dark surround.
Point lights reflect as specks. In this library's measurement they failed LIGHT-HIGHLIGHTS while every other check passed.
Measure every gold frame with `light_qc --gold`. A pass is a floor, not approval.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026). Conditions: `light_qc`, 480×270, 48 spp, `--stage lookdev`, heavy machine load.
>
> | Rig | LIGHT-CLIP (≤0.02) | LIGHT-HIGHLIGHTS (0.03–0.40) | FORM-RANGE (≥0.35) | SEPARATION (≥0.12) | GOLD-HUE (25–60°) | GOLD-SAT (≥0.30) | s/frame |
> |---|---|---|---|---|---|---|---|
> | studio: softbox + 2 strips + top | **0.0219 FAIL** | 0.356 | 0.619 | 0.593 | 46.7 | 0.408 | 14.0 |
> | point: 3 point lights | 0.0017 | **0.024 FAIL** | 0.461 | 0.208 | 45 | 0.505 | 12.2 |
>
> - The studio rig's strips have since been reduced from 220 to 180 W·scale² in `metal_studio()`. A re-measure is pending.
> - The s/frame figures were taken under heavy load, so they are contaminated: do not compare the two rigs' costs from them.
> - Gold base colour: physicallybased.info [1.059, 0.773, 0.307], with red clamped to 1.0 in 3.6.

Scripts:
- `${CLAUDE_SKILL_DIR}/scripts/lighting_rigs.py`: `metal_studio`, `point_lights`, `render_mask`.
- `${CLAUDE_SKILL_DIR}/scripts/light_qc.py`: system python with PIL and numpy.
- `lib/starframe/bl.py`: `gold`, `area_light`, `set_stage`.
- Examples: `${CLAUDE_SKILL_DIR}/examples/demo_gold_lighting.py`, and the turntable `3d-modeling-materials/examples/demo_metal_emblem.py`.

---

## 1. Large soft sources and strips (`metal_studio`)

**Principle.** "Metal shows what it reflects" (`lighting_rigs.py:3-6`).
- A large area light reflects as a broad gradient, which models the curvature of the form.
- A long thin strip reflects as a clean line that runs along each bevel.
- A dark world supplies the contrast between them.
- A point light is tiny in reflection, so almost every pixel reflects the dark world and the metal shows specks instead of form (HIGHLIGHTS 0.024).

**When to use.** Any hero metal: emblems, rings, gold letters and trophies.

**Steps.**
```python
import lighting_rigs as LR
LR.metal_studio(target=(0, 0, 1.2), scale=1.0, warm=(1.0, 0.95, 0.88), cool=(0.85, 0.92, 1.0), power=1.0)
```

| Light | Power (W) | Size (m) | Offset from target (× scale) | Colour |
|---|---|---|---|---|
| Softbox | 350·p·s² | 2.5 × 1.5 | (−2.2, −3.0, +1.6) | warm |
| StripL | 180·p·s² | 0.15 × 3.0 | (−1.6, −0.6, +0.1) | warm |
| StripR | 180·p·s² | 0.15 × 3.0 | (+1.7, −0.4, +0.2) | cool |
| Top | 120·p·s² | 1.5 square | (0, −0.8, +2.2) | white |

- All four are `bl.area_light(name, energy, location, target, size, size_y, color, spread_deg=180)`, aimed at `target` with `look_at`.
- `scale` moves the lights outward and multiplies power by s². This keeps the exposure constant when the subject is bigger (derived from the code; the inverse-square reasoning is a practice note, unsourced).
- Keep the world dark: the demos use `bl.world(color=(0.004, 0.004, 0.006))` and a floor of base 0.02, roughness 0.35.

**Common mistakes.**
- **Lighting metal with small sources.** This is the `point_lights()` rig, kept on purpose as the failure case: three 220 W points with radius 0.02 m.
- **Strips so hot that they clip.** The studio rig measured LIGHT-CLIP 0.0219 at 220 W strips. `metal_studio()` now uses 180 W strips, and `demo_metal_emblem.py` was brought down to 180 W too (20 Nov); re-measure clipping before relying on either.
- **Strips spilling onto the floor and background.** Narrow the `spread_deg`. A narrower Spread works "like a gridded softbox" (L5).
- **Lighting a flat plate instead of fixing the model.** Missing bevels cannot be fixed with light. Run `mesh_integrity` GEO-BEVEL-HIGHLIGHT (≤ 0.05) first.

**How to test.**
```
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_gold_lighting.py -- --out OUT_studio --render 1 --stage lookdev --res 480x270 --samples 48
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_gold_lighting.py -- --out OUT_point --render 1 --stage lookdev --res 480x270 --samples 48 --opt variant=point
python3 ${CLAUDE_SKILL_DIR}/scripts/light_qc.py OUT_studio/frames/f0001.png --mask OUT_studio/mask.png --out OUT_studio/qc_light --gold
```
`light_qc` exits 1 on any failure and writes `qc_light.json/.md`.

**References.**
- L4 Light Objects (Area shapes and sizes; Radius: "larger is softer"), https://docs.blender.org/manual/en/3.6/render/lights/light_object.html (3.6).
- L5 Cycles Light Settings (Spread), https://docs.blender.org/manual/en/3.6/render/cycles/light_settings.html (3.6).

**Needs Director approval.** At normal speed: whether the gold reads as polished gold, whether the warm/cool split suits the brand, and whether the highlights flatter the mark's shape.

---

## 2. Gold material values

**Principle.**
- Use measured optical data, not a guessed orange.
- `bl.gold(name="Gold", roughness=0.22, tint=1.0)` builds a Principled BSDF with metallic 1, base colour `GOLD_LINEAR = (1.0, 0.773, 0.307)` × `tint` (clamped to 1) and roughness 0.22. The demos use 0.2.
- The base colour is physicallybased.info "Gold" `color`, with its red channel of 1.059 clamped for a 3.6 Base Color (M11).

**When to use.** All gold. For other metals, M11 gives these `color` values:
- Brass [0.91, 0.778, 0.423]
- Copper [0.932, 0.623, 0.522]
- Silver [0.991, 0.985, 0.974]
- Aluminium [0.916, 0.923, 0.924]
- Chromium [0.654, 0.685, 0.701]

Pass them as `bl.principled(name, base=..., metallic=1.0, roughness=...)`.

**Steps.**
```python
gold = bl.gold("Gold", roughness=0.2)
bl.assign(obj, gold)
```

**Common mistakes.**
- **Inventing a gold colour.** STARBOY used one untextured gold, (1.0, 0.56, 0.16) at roughness 0.20–0.30 (`audit/STARBOY_AUDIT.md:198`). Its green is 0.56 against the measured 0.773, so it is more orange (derived).
  - Critic: "The gold doesn't yet read as gold. It reads as dark bronze with bright edges" (`audit/STARBOY_AUDIT.md:559`).
  - The rear mixed in dark brown (0.050, 0.022, 0.007) at roughness 0.46, which gave dark brown cells (`:616-617`).
- **Pushing saturation in linear light.** HOME MADE did this and Filmic Medium High Contrast clipped gold's blue channel (`audit/HOMEMADE_AUDIT.md:240`). That is why the GOLD-HUE and GOLD-SAT checks exist (`light_qc.py:14-17`).
- **Treating the 4.x edge tint as sourced.** Mapping M11 `specularColor` [1.001, 0.985, 0.523] to the 4.x Specular Tint is an inference, not stated in the source (M11).
- **Using the roughness values as references.** The roughness choice (0.2–0.22 here) is a practice value (unsourced).

**How to test.** `light_qc --gold` computes GOLD-HUE (median hue of subject pixels whose max channel is ≥ 0.35; window 25–60°) and GOLD-SAT (median saturation; ≥ 0.30).

**References.**
- M11 physicallybased.info, https://api.physicallybased.info/materials (live data 2026-11-20).
- M12 Johnson & Christy Au, https://refractiveindex.info/?shelf=main&book=Au&page=Johnson (n/k values not extracted).
- M10 Principled BSDF 3.6, https://docs.blender.org/manual/en/3.6/render/shader_nodes/shader/principled.html.

**Needs Director approval.** Gold tint and roughness, which are part of the brand colour. Judge them on a calibrated display, not by GOLD-HUE alone.

---

## 3. Measuring a lit frame (`light_qc`)

**Principle.** The checks measure the PNG as the audience will see it (display-referred). The subject is defined by a mask of the subject's own objects.

**Steps.**
1. Render the frame.
2. Call `LR.render_mask(names, path, samples=16)`. It hides every other mesh, curve, text and volume object, turns on film transparency and the clay override, renders an RGBA mask, and then restores everything (`lighting_rigs.py:180-208`).
3. Run `light_qc.py FRAME --mask MASK --out OUT_BASE [--gold] [--beam-mask BEAM --min-beam-contrast 0.10] [--profile metal|beam]`.

| ID | What is measured (`light_qc.py:48-118`) | Pass |
|---|---|---|
| LIGHT-SUBJECT | mask has pixels (alpha > 0.5) | > 0 |
| LIGHT-CLIP | share of subject pixels with any channel ≥ 0.99 | ≤ 0.02 |
| LIGHT-HIGHLIGHTS (metal) | share of subject pixels with max channel ≥ 0.75 | 0.03–0.40 |
| LIGHT-FORM-RANGE (metal) | subject luma p95 − p5 (Rec. 709 weights) | ≥ 0.35 |
| LIGHT-SEPARATION | \|mean subject luma − mean surround luma\|. The surround is the subject's bounding box, padded by max(4 px, 8 % of its extent), minus the subject | ≥ 0.12 |
| GOLD-HUE / GOLD-SAT (`--gold`) | median HSV hue and saturation of subject pixels with max channel ≥ 0.35 | 25–60° / ≥ 0.30 |

**Common mistakes.**
- **Relying on CLIP, FORM and SEPARATION to catch the point-light failure.** They do not: the point rig passed all three. Only HIGHLIGHTS caught it.
- **Masking the wrong objects.** A mask that includes the floor or other objects dilutes every number.

**Needs Director approval.** A PASS only rules out measurable faults. It is never approval, and neither are AI critic scores.

---

## 4. Dark and night scenes, tone mapping, motion

**Principle.** Gold in low light falls to brown unless something bright is placed for it to reflect. Tone mapping and noise control also change how the gold reads.

**Steps.**
- **Night.** Keep a soft source and strips placed relative to the subject in night shots too, motivated as moon or sky glow (practice note, unsourced). Measure LIGHT-SEPARATION and record `subject_luma` from the report notes.
- **Stage settings.** `bl.set_stage` pins Filmic with the Medium High Contrast look in 3.6 (L11; `bl.py:510-515`). It sets Filter Glossy (`blur_glossy`) to 1.0, which L3 calls "a good starting value", and turns caustics off.
- **Fireflies.** For fireflies from hot, small reflections, use Clamping Direct/Indirect (L3; 0.0 disables) before adding samples (practice note).
- **Motion blur.** Use native blur. The `motion`, `lookdev` and `final` stages set `use_motion_blur` with shutter 0.5 frames, which is 180° (C2, C12; `bl.py:474-476`).

**Common mistakes.**
- **Underlit gold at night.** STARBOY's night gold became "brown blobs", with mean luma of symbol pixels ≈ 49–60 against a sky of ≈ 18–23 (`audit/STARBOY_AUDIT.md:247`, `:532`). The audit's hypothesis is that no rim or key light was designed for the night deck. Its proposed test is a gold mean luma of at least 110 (8-bit) and at least 4:1 contrast against the sky (`:539`).
- **Large plain faces.** A "big flat mirror will flash to white or drop to black as it passes 180 degrees" (`audit/STARBOY_AUDIT.md:597`).
- **Motion blur by re-rendering.** HOME MADE rendered fast frames 3–6 times and averaged them. That cost 172–213 s per frame per process against 61–116 s without (`audit/HOMEMADE_AUDIT.md:262`), and averaging 8-bit display-referred frames produced ghosting (`:554`).
- **Raising samples on metal by default.** HOME MADE multiplied samples by 1.5 on metal (`audit/HOMEMADE_AUDIT.md:266`). Measure the cost with `render_bench` before doing the same.

**How to test.**
- Run `light_qc` on a still from each lighting state: day, night and the turntable extremes.
- Measure cost with `python3 ${CLAUDE_SKILL_DIR}/../film-quality-production/scripts/render_bench.py summarize OUT/frames/render_log.json`. It flags a run CONTAMINATED when the load average exceeded the core count.
- Turntable (motion stage, 20° over 2 s): `blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/../3d-modeling-materials/examples/demo_metal_emblem.py -- --out OUT --render 1 --stage motion`.

**References.**
- L3 Light Paths, https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/light_paths.html.
- L11 Color Management, https://docs.blender.org/manual/en/3.6/render/color_management.html.
- C2 RED shutter angle, https://www.reddigitalcinema.com/red-101/shutter-angle-tutorial.
- C12 Motion Blur, https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/motion_blur.html.
- All Blender pages are 3.6.

**Needs Director approval.** The turntable at normal speed: whether highlights travel smoothly across the bevels, with no flashing, strobing or dead dark passes, and whether the night gold still reads as gold. Stills and critic scores cannot judge motion: "Nobody judged the film at speed" was a root cause in STARBOY (`audit/STARBOY_AUDIT.md:315-319`).
