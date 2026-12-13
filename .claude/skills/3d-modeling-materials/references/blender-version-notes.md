# Blender 3.6 LTS vs 4.x: API changes that break scripts, and how bl.py handles them

The library targets Blender 3.6.23 LTS, run through the `blender36` wrapper. The stack also lists 4.5 LTS (SOURCES.md header).
These notes list the 3.6 → 4.x changes in the official release notes (SOURCES §7) that touch this library's scripts, and what `lib/starframe/bl.py` and the skill scripts do about each.
Every number in this library was measured in 3.6. A version change alters the look, so the numbers and approvals do not carry over.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026)
> - All demo results (GEO-*, light_qc, s/frame) came from `blender36`, the Blender 3.6 LTS wrapper (`~/.local/bin/blender36`, which adds `--gpu-backend opengl`). Nothing has been measured on 4.x in this library.
> - The gold base colour from physicallybased.info is [1.059, 0.773, 0.307]. Its red channel is clamped to 1.0 for a 3.6 Base Color (`bl.GOLD_LINEAR`, `bl.py:26-30`).
> - The curve-to-mesh weld fix (`bl.to_mesh`, `remove_doubles` 1e-6 m) and the volume-aware clay override (`bl.set_stage`) were both measured in 3.6 only.

Version flags in code:
- `bl.V4 = bpy.app.version >= (4, 0, 0)` (`bl.py:24`).
- `emblem_builder.V41 = bpy.app.version >= (4, 1, 0)` (`emblem_builder.py:27`).
- Every render log and stage result records `bpy.app.version_string` (`bl.py:520`, `:535`). Compare numbers only between runs whose recorded version matches.
- The plain `blender` wrapper points at `/Applications/Blender.app`. Its version is not recorded anywhere in this library, so check it before use.

---

## 1. Principled BSDF sockets (4.0)

**Principle.** 4.0 renamed several Principled BSDF inputs and changed one input's type (R1, R2; R12 confirms the 4.5 names). A script that indexes `node.inputs["Specular"]` raises KeyError on 4.x.

**When to use.** Any material code, including `principled()`, `gold()`, `wood_material()` and the water and lighting materials.

**Steps.** Always go through `bl._bsdf_input(node, name)` (`bl.py:221-231`) or `bl.principled(name, base=..., metallic=..., roughness=..., **inputs)`, where `Emission_Strength=2.0` becomes the input "Emission Strength". The table shows what each changed socket does:

| 3.6 name (M10) | 4.x name (R1/R2/R12) | bl.py |
|---|---|---|
| Specular | Specular IOR Level | mapped |
| Emission (colour) | Emission Color | mapped |
| Clearcoat / Clearcoat Roughness | Coat Weight / Coat Roughness | mapped (R1 says "Coat → Coat Weight"; 3.6's socket is `Clearcoat`) |
| Subsurface | Subsurface Weight | mapped |
| Transmission | Transmission Weight | mapped |
| Sheen | Sheen Weight | mapped |
| Subsurface Color | removed (use Base Color) | KeyError, by design |
| Transmission Roughness | no 4.5 counterpart | KeyError |
| Specular Tint (float) | Specular Tint (colour, F82 edge tint on metals) | not converted. A float passed to a colour socket fails, so pass an RGB tuple on 4.x |

**Common mistakes.**
- **Indexing sockets by name directly.** `woodwork.py:80` uses `bsdf.inputs["Normal"]`, which is safe because the name is the same in both versions. Any other direct name lookup is a risk.
- **Mapping `specularColor` to Specular Tint as if sourced.** Mapping physicallybased.info's gold `specularColor` [1.001, 0.985, 0.523] to the 4.x Specular Tint is an inference that the JSON does not state (M11). `bl.gold()` sets no edge tint in either version.
- **Comparing looks across the version change.** In 4.0, layering became more energy-conserving, so materials "can render slightly darker or lighter". Multiple-scattering GGX also became the default (R2, R3). Re-measure the gold with `light_qc` on 4.x; the 3.6 GOLD-HUE and GOLD-SAT results do not transfer.

**How to test.** Build every demo with `--render 0` in the target version. This builds the scene and saves the .blend in seconds, without rendering (`demo.py` docstring), and surfaces KeyError or AttributeError.

**References.**
- R1 4.0 Python API: https://developer.blender.org/docs/release_notes/4.0/python_api/
- R2 4.0 Shading: https://developer.blender.org/docs/release_notes/4.0/shading/
- R12 4.5 Principled manual: https://docs.blender.org/manual/en/4.5/render/shader_nodes/shader/principled.html
- M10 3.6 Principled: https://docs.blender.org/manual/en/3.6/render/shader_nodes/shader/principled.html
- M11 physicallybased.info: https://api.physicallybased.info/materials

**Needs Director approval.** Any material look rendered in a new version, including looks already approved in 3.6.

---

## 2. Colour management: Filmic → AgX (4.0)

**Principle.** 3.6 defaults to Filmic (L11). In 4.0, AgX "replaces Filmic as the default in new files", and Filmic is deprecated by 4.5 (R4, L12). Pin the transform explicitly so renders are reproducible.

**Steps.**
- `bl.set_stage()` sets `view_transform` to "AgX" on 4.x and "Filmic" on 3.6.
- It sets `look` to "AgX - Medium High Contrast" on 4.x and "Medium High Contrast" on 3.6.
- Both assignments sit inside a `try/except TypeError` (`bl.py:510-515`).

**Common mistakes.**
- **Trusting the 4.x look name.** AgX look names are UNVERIFIED: they were not found on the fetched 4.5 manual or the 4.0 notes (SOURCES L12 and summary). If "AgX - Medium High Contrast" is wrong, `set_stage` now prints `SF_WARN view transform/look not set ...` with the values left in place (before 20 Nov the `except` swallowed the error silently). On 4.x, still print `bpy.context.scene.view_settings.look` after `set_stage` and record it.
- **Ignoring the tone mapping's effect on brand colours.** It changes measured colour. HOME MADE: Filmic Medium High Contrast turned white letters grey (median 204/198/186 against the artwork's 252/251/252). It also clipped gold's blue channel when saturated in linear light (`audit/HOMEMADE_AUDIT.md:240`).

**How to test.** Use `light_qc` GOLD-HUE (25–60°) and GOLD-SAT (≥ 0.30) on the same frame in both versions, and record the view transform and look next to the numbers.

**References.**
- R4 4.0 Color Management: https://developer.blender.org/docs/release_notes/4.0/color_management/
- L11 3.6 Color Management: https://docs.blender.org/manual/en/3.6/render/color_management.html
- L12 4.5 Color Management: https://docs.blender.org/manual/en/4.5/render/color_management.html

**Needs Director approval.** The view transform and look are a grading decision. Changing them changes every approved frame.

---

## 3. Normals: Auto Smooth removed (4.1)

**Principle.**
- 4.1 removed `Mesh.use_auto_smooth` and `auto_smooth_angle`; Auto Smooth became a "modifier node group asset" (R6, R7).
- 4.1 also removed `create_normals_split`, `calc_normals_split` and `free_normals_split`. Use `Mesh.corner_normals` instead. `MeshLoop.normal` is read-only, and custom normals are set with `normals_split_custom_set(...)`.
- In 3.6, both Bevel Harden Normals and Weighted Normal require Auto Smooth on (M1, M4).

**Steps.** `emblem_builder.solid()` sets Auto Smooth only when `not V41` (`emblem_builder.py:57-59`).

**Common mistakes.**
- **Porting a 3.6 Auto Smooth call unguarded.** HOME MADE fixed its crumpled-foil letters with "auto-smooth at 28°" (`look2.py` L168–169, `audit/HOMEMADE_AUDIT.md:239`). That call raises AttributeError on 4.1+.
- **Assuming shading parity on 4.1+.** The exact asset name ("Smooth by Angle"), and whether Harden Normals still needs anything on 4.1+, are UNVERIFIED (SOURCES summary). Compare a still from each version.
- **Deformation blur with Auto Smooth on (3.6).** Deformation blur does not work on objects with Auto Smooth enabled (C12).

**How to test.** Build in each version, then run the same `light_qc` metal checks on a still.

**References.**
- R6 4.1 Python API: https://developer.blender.org/docs/release_notes/4.1/python_api/
- R7 4.1 Modeling: https://developer.blender.org/docs/release_notes/4.1/modeling/
- M4 Weighted Normal: https://docs.blender.org/manual/en/3.6/modeling/modifiers/modify/weighted_normal.html

---

## 4. Animation data: slotted Actions (4.4)

**Principle.** In 4.4, `action.fcurves`, `action.groups` and `action.id_root` became "legacy API": they operate on the first slot only, and "This legacy API will be removed in Blender 5.0" (R10). `keyframe_insert` "still works in 4.4" unchanged.

**Where the library touches it.**
- `bl.bake()` sets LINEAR interpolation through `data.action.fcurves` (`bl.py:334-338`).
- `demo_projector_beam.py:47-50` does the same on the material's action.
- Both work on 4.4–4.5 and break on 5.0.

**Steps for a 5.0 port.**
- Read F-curves with `action.layers[0].strips[0].channelbag(action.slots[0]).fcurves` (R10).
- After assigning `animation_data.action`, also set `animation_data.action_slot = action.slots[0]`, because the slot may not be assigned automatically.

**How to test.** `bl.export_track` writes the evaluated motion per frame. Diff the `track.json` from both versions; it must be identical for the same plan.

**References.** R10 4.4 Python API: https://developer.blender.org/docs/release_notes/4.4/python_api/. R5 4.0 Animation & Rigging (slider ranges change from 0…1 to −1…1): https://developer.blender.org/docs/release_notes/4.0/animation_rigging/

---

## 5. Render, light and engine settings (4.0 – 4.5)

**Principle.** Several settings moved or were renamed. The table shows each change and whether this library touches it.

| Change (source) | This library | Status |
|---|---|---|
| Motion blur position moved: `scene.cycles.motion_blur_position` → `scene.render.motion_blur_position` (R9, 4.2) | `set_stage` sets only `scene.render.use_motion_blur` and `motion_blur_shutter = 0.5` (180°, C2/C12) (`bl.py:474-476`) and never sets the position | unaffected. The 4.2 name of `use_motion_blur` is UNVERIFIED (R9 typo "user_motion_blur") |
| `light.cycles.cast_shadow` → `light.use_shadow` (R9, L5) | not used. `lighting_rigs` sets `Object.visible_shadow` on the beam cone (`lighting_rigs.py:116`) | unaffected |
| `Material.blend_method` → `surface_render_method` (R9) | used once: `cinematography/examples/demo_horizon_ascent.py:38` (`"HASHED"`) | breaks on 4.2+. Guard it with the version flag |
| EEVEE identifier → `BLENDER_EEVEE_NEXT` (R8, R9) | `STAGES` uses only `CYCLES` and `BLENDER_WORKBENCH` (`bl.py:408-426`) | unaffected. HOME MADE v1 was EEVEE (`audit/HOMEMADE_AUDIT.md:191`), so its scripts would break on 4.2+ |
| `bpy.ops` context-override dict removed; use `context.temp_override(...)` (R1) | `bl.py` calls `render.render` and `wm.save_as_mainfile` without overrides | unaffected |
| `BVHTree.FromObject` needs an evaluated depsgraph (R1, M9) | `mesh_integrity` uses `FromBMesh` on the evaluated mesh (`mesh_integrity.py:43-54,94`) | unaffected |
| `MeshEdge.bevel_weight` and `crease` removed; use the `bevel_weight_edge` and `crease_edge` attributes (R1) | Bevels use `limit_method='ANGLE'` (`emblem_builder.py:53`, `woodwork.py:99`) | unaffected. Switching to WEIGHT on 4.x needs the attribute |
| `Mesh.calc_normals` removed (R1) | bmesh `recalc_face_normals` and `normal_update` (`bl.py:197`, `mesh_integrity.py:51`) | unaffected |
| Node group `tree.inputs/outputs` → `tree.interface` (R1) | no node groups are built | unaffected |
| Bump/displacement default distance changed (R11, 4.5) | `woodwork.wood_material` Bump sets Strength only (`woodwork.py:64-65`) | look changes on 4.5. Set Distance explicitly (R11: "set it back to 1.0") |
| `scene.render.frame_path()` can fail on Path Template errors (R11) | `render_frames` sets `render.filepath` directly | unaffected |
| `displacement_method` → `bpy.types.Material`; light probe types renamed (R6/R7, 4.1) | not used | unaffected |
| Workbench preview | `blocking_wb` is gated by `SF_ALLOW_GPU_PREVIEW=1` (`bl.py:457-459`) | a policy gate, not a version difference |

**Common mistakes.**
- **Assuming nodes outside SOURCES behave the same.** SOURCES.md has no 4.x notes on the Wave, Noise (4D) or legacy MixRGB nodes used in `woodwork.py`, `lighting_rigs.py` and `cloud_slab`. Treat their 4.x behaviour as unverified until a still matches.
- **Assuming the denoiser is the same.** The OIDN version bundled with 3.6 and 4.5 is UNVERIFIED (Q7), so denoised looks can differ.

**References.**
- R8 4.2 EEVEE: https://developer.blender.org/docs/release_notes/4.2/eevee/
- R9 4.2 Python API: https://developer.blender.org/docs/release_notes/4.2/python_api/
- R11 4.5 Python API: https://developer.blender.org/docs/release_notes/4.5/python_api/
- C12 Motion Blur: https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/motion_blur.html
- L5 Light settings: https://docs.blender.org/manual/en/3.6/render/cycles/light_settings.html
- Q7 OIDN: https://www.openimagedenoise.org/

---

## 6. Porting checklist (3.6 → 4.5)

1. Run each demo with `--render 0` in both versions: `blender36 ...` and the 4.5 binary, whose wrapper path is not recorded in this library. Any KeyError or AttributeError points at a row above.
2. Diff the `track.json` files (§4). The animation must be identical.
3. Run `mesh_integrity` on the emblem parts in 4.5. The GEO results should match 3.6, because topology is version-independent; the shading is not.
4. Render the gold demo at the same stage in both versions and run `light_qc --gold`. Record the view transform and look (§2). Expect differences (R2 energy changes, AgX).
5. Record the version with every number, using `manifest.json` → `settings.blender`.

**Common mistakes.** Mixing 3.6 and 4.x frames in one sequence. The tone mapping and BSDF energy differ, so every join becomes a visible cut (practice note, unsourced). Render a sequence with one version.

**Needs Director approval.** A version switch on a production that already has approved looks. Approvals recorded with `gate.py approve` refer to frames made with one version; they do not carry over to the other.
