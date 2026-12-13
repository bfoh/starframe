# Metal emblem modelling: outlines to welded, bevelled solids

Turn 2D outlines (in metres) into closed, welded solids. Add a mesh Bevel that carries highlights, hardened and weighted normals, and optional raised tiers.
Polished metal shows its form only through the highlights its bevels reflect, so every part must pass `mesh_integrity` (GEO-*) before it is lit.
Size every feature in pixels at the delivery resolution, not in scene units.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026)
> - Converting a filled, extruded 2D curve to a mesh left the caps unwelded (duplicate vertices, open edges, and a Bevel that self-intersected). `bl.to_mesh` now welds by default (`remove_doubles` at 1e-6 m, then `recalc_face_normals`). Since that change, every emblem part PASSES.
> - `demo_bevel_topology`:
>   - **A_no_bevel** fails only GEO-BEVEL-HIGHLIGHT (hard-edge length fraction 0.505 > 0.05). Sharp edges cannot catch highlights.
>   - **B** (bevelled + tier) passes every check.
>   - **C_broken** fails GEO-MANIFOLD, GEO-DOUBLES, GEO-WINDING, GEO-SELF-INTERSECT and GEO-BEVEL-HIGHLIGHT.
> - Gold base colour: physicallybased.info [1.059, 0.773, 0.307], with red clamped to 1.0 for 3.6 (`bl.GOLD_LINEAR`).
> - The same bevelled emblem under the gold studio rig: LIGHT-HIGHLIGHTS 0.356, FORM-RANGE 0.619. See `cinematic-lighting-vfx/references/metal-and-gold-lighting.md`.

Scripts: `${CLAUDE_SKILL_DIR}/scripts/emblem_builder.py`, `${CLAUDE_SKILL_DIR}/scripts/mesh_integrity.py` and `lib/starframe/bl.py` (`curve_from_polys`, `to_mesh`, `gold`). Each script puts `STARFRAME/lib` on `sys.path` itself (`emblem_builder.py:18-21`). Inside Blender, add `${CLAUDE_SKILL_DIR}/scripts` to `sys.path` and `import emblem_builder as EB`.

---

## 1. Outline to welded solid

**Principle.** A filled, extruded 2D curve is the quickest route from a traced outline to a solid (M3, T4). Its conversion, however, produces caps that are not welded to the side walls (measured). A solid must be a single closed, welded shell with consistent winding before any bevel; otherwise the Bevel modifier self-intersects.

**When to use.** Any emblem, mark or letter outline. Outlines come from `starframe.shapes` (`star(points=5, r_out=1.0, r_in=0.4, rot_deg=90.0)`, `ring(r_out=1.0, r_in=0.8, n=96)` returning `[outer CCW, inner CW]`, `circle(r=1.0, n=64, cw=False)`, `rect(w, h, cx=0.0, cy=0.0)`) or from the traced JSON written by `studio-identity-typography/scripts/logo_reconstruct.py`. Outer boundaries run counter-clockwise and holes clockwise. Check with `shapes.signed_area(poly)`: it is > 0 for CCW.

**Steps.**
```python
from starframe import bl, shapes
import emblem_builder as EB
o = EB.solid("Star", [shapes.star(5, 0.5, 0.21)], depth=0.06, bevel_width=0.025, mat=bl.gold("Gold", roughness=0.2))
```
`solid(name, polys, depth, bevel_width=0.0, segments=3, angle_deg=30.0, profile=0.5, mat=None, z_offset=0.0, weighted_normals=True)` runs these steps:
1. `bl.curve_from_polys(name+"_curve", polys, extrude=depth/2, bevel=0.0)` builds a filled 2D curve (`fill_mode BOTH`) from cyclic POLY splines.
2. `bl.to_mesh(obj, name, weld=True, weld_dist=1e-6)` evaluates the curve to a mesh, merges doubles, recalculates normals and deletes the curve.
3. It moves the vertices so the back face sits at `z_offset` and the front at `z_offset+depth`.

Keep the curve bevel at 0. A curve bevel rounds every edge equally, while a mesh Bevel with an angle limit keeps corners crisp (`emblem_builder.py:6-7`).

**Common mistakes.**
- Bevelling a mesh made by `bl.to_mesh(..., weld=False)` or by Object > Convert to Mesh (T4) without welding. The result has duplicate vertices, open edges and Bevel self-intersections (measured above).
- Using a large weld distance, which merges real detail. The default is 1e-6 m. Keep it far below the smallest feature (practice note, unsourced).
- Shipping brand geometry that has not been checked. STARBOY left 33 ribbon self-overlaps (`audit/STARBOY_AUDIT.md:614`) and 364 unmatched open edges in one symbol (`:624`).

**How to test.** Run `mesh_integrity.check(obj)` and then `evaluate(res)`. GEO-MANIFOLD, GEO-DOUBLES, GEO-WINDING, GEO-VOLUME-SIGN and GEO-SELF-INTERSECT must all pass (all `== 0`, or `> 0` for volume). See `mesh-integrity.md`.

**References.** M3 Curve Geometry: Extrude & Bevel, https://docs.blender.org/manual/en/3.6/modeling/curves/properties/geometry.html (3.6). T4 Convert, https://docs.blender.org/manual/en/3.6/scene_layout/object/editing/convert.html (3.6). M5 Merge by Distance, https://docs.blender.org/manual/en/3.6/modeling/meshes/editing/mesh/cleanup.html (3.6). M7 bmesh API, https://docs.blender.org/api/3.6/bmesh.html (3.6).

**Needs Director approval.** Whether the silhouette matches the approved mark. `studio-identity-typography` measures that fidelity separately. Integrity PASS is not approval: "Technical geometry validation does not constitute creative approval." (Director, 13 Nov, `audit/STARBOY_AUDIT.md:114`).

---

## 2. Bevels that carry highlights

**Principle.** Polished metal has almost no diffuse shading, so its form is read from the highlights it reflects. A 90° unbevelled edge has no surface turned toward the light, so it shows no highlight line and the solid reads as stacked flat plates (`mesh_integrity.py:17-20`). A small rounded bevel gives every edge a band of normals that sweeps through the light's reflection.

**When to use.** Every metal or glossy hero solid: emblems, rings, letters.

**Steps.**
- `EB.solid(..., bevel_width=bw)` adds a Bevel modifier with:
  - `segments=3` and `profile=0.5`. M1: Shape has no effect below 2 segments.
  - `limit_method='ANGLE'` at `angle_deg=30`. Only edges sharper than 30° are bevelled, so the many small steps of a traced or 128-segment outline stay unbevelled. That last point is derived from the code.
  - `use_clamp_overlap=True` and `harden_normals=True`.
- In 3.6 it also sets `use_auto_smooth=True` and `auto_smooth_angle=30°`, because Harden Normals "need[s] custom normals data" (M1). On 4.1 and later it skips this step: Auto Smooth was removed (R6/R7, `emblem_builder.py:27,57-59`).
- `EB.emblem(..., bevel_frac=0.02)` sets `bw = bevel_frac × max(width, height)` of the outline. The docstring range is 1.5–3 %. The demos use 0.025 for the star and 0.012 for the thin ring band. Tiers get 0.8 × bw.

**Common mistakes.**
- **Leaving edges unbevelled.** A_no_bevel measured a 0.505 hard-edge fraction. HOME MADE v2's letters "read as matte grey plaster with hard 90° edges… crumpled-foil texture" (`audit/HOMEMADE_AUDIT.md:475`). Their flat-shaded curved sides mirrored the softboxes facet by facet until auto-smooth at 28° fixed it (`:488`, `:239`).
- **Extruding too thin.** ident_v3's letters were 7.2 px deep on a cap height of about 90 px (≈8 %) and read as flat text. v2 used 26 px (29 %) (`audit/HOMEMADE_AUDIT.md:194`). STARBOY's ring is 8 % deep and reads as a thin disc edge-on (`audit/STARBOY_AUDIT.md:609`).
- **Leaving large plain faces.** A "big flat mirror will flash to white or drop to black as it passes 180 degrees" (`audit/STARBOY_AUDIT.md:597`). Break such faces up with tiers or relief (section 4).
- **Deforming the emblem.** In 3.6, deformation motion blur does not work on objects with Auto Smooth enabled (SOURCES C12). Rigid transforms use object blur and should be unaffected (derived). An emblem that deforms needs a different normal strategy (practice note, unsourced).
- **Leaving object scale unapplied.** Bevel widths and measurements are then wrong. GEO-SCALE warns "apply scale before bevels / measurements" (`mesh_integrity.py:147`).

**How to test.**
- GEO-BEVEL-HIGHLIGHT requires `hard_edge_length_frac <= 0.05`. The value is the share of edge length whose dihedral angle exceeds 60°. Every edge counts toward the total, including flat interior cap edges, so a fully unbevelled solid scores about 0.5, not 1.0 (A = 0.505).
- A 3-segment round bevel splits a 90° turn into steps of about 22.5°, so it passes (derived).
- Then render and run `light_qc` LIGHT-HIGHLIGHTS (window 0.03–0.40).

**References.** M1 Bevel Modifier, https://docs.blender.org/manual/en/3.6/modeling/modifiers/generate/bevel.html (3.6). C12 Cycles Motion Blur, https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/motion_blur.html (3.6). R6 4.1 Python API, https://developer.blender.org/docs/release_notes/4.1/python_api/.

**Needs Director approval.** Watch a turntable at normal speed: `demo_metal_emblem.py` turns 20° over 2 s. The question is whether the highlight lines travel cleanly along the edges and whether the bevel width suits the mark's style. Crisp and thin versus soft and wide is a brand decision.

---

## 3. Weighted normals

**Principle.** With smooth shading and a bevel, a large flat face can pick up gradients from the bevel normals. The Weighted Normal modifier weights vertex normals by face area and/or corner angle, which keeps big faces flat while bevels stay round (M4). Weight 50 is uniform, and Face Influence reads Bevel's Face Strength.

**When to use.** Always together with a bevel on hard-surface parts (`solid()` default `weighted_normals=True`).

**Steps.** `solid()` adds `WEIGHTED_NORMAL` with `keep_sharp=True` after the Bevel and marks every polygon smooth (`emblem_builder.py:60-64`).

**Common mistakes.**
- **3.6: no weighted normals without a bevel.** In 3.6 the modifier "requires custom normals to be enabled", which means Auto Smooth on (M4). Until 20 Nov `solid()` enabled Auto Smooth only inside the bevel branch, so `solid(..., bevel_width=0, weighted_normals=True)` got no weighted normals in 3.6. *Fixed:* it now enables Auto Smooth on 3.6 whenever a bevel or weighted normals are requested (never on 4.1+, where the attribute is gone, R6).
- **4.1 and later: parity unverified.** Whether Harden Normals still needs anything there is UNVERIFIED (SOURCES summary). Compare a still from each version before trusting 4.x shading.

**How to test.** No GEO check measures normal quality. Judge a lookdev still for gradients across the flat faces. `light_qc` LIGHT-FORM-RANGE (≥ 0.35) catches only gross flatness.

**References.** M4 Weighted Normal Modifier, https://docs.blender.org/manual/en/3.6/modeling/modifiers/modify/weighted_normal.html (3.6). R7 4.1 Modeling, https://developer.blender.org/docs/release_notes/4.1/modeling/.

**Needs Director approval.** None beyond the lookdev still, unless shading artefacts show at speed.

---

## 4. Raised tiers (relief)

**Principle.** A single plate reads as a cut-out. An inner outline stepped forward creates relief that catches light at different depths. STARBOY critic: "the sculpture is a plain extrusion with no relief" (`audit/STARBOY_AUDIT.md:199`).

**When to use.** Flat marks that must read as sculpted metal, especially under a slow turn.

**Steps.**
```python
root, parts = EB.emblem("Star", [shapes.star(5, 0.5, 0.21)], depth=0.06, bevel_frac=0.025,
                        tiers=((0.66, 0.03),), mat=gold)   # demo_metal_emblem.py:35-36
```
`emblem(name, outer_polys, depth=0.08, bevel_frac=0.02, tiers=((0.62, 0.035),), mat=None, upright=True)` returns `(root_empty, parts)`.
- Each tier `(k, dz)` is the WHOLE outline (outer and holes) scaled by `k` about the outer's **area** centroid, extruded `dz` in front of the previous tier. With `back_tiers=True` (default) the tiers are mirrored on the back, so a turning emblem has a designed reverse.
- The parts are parented to an empty.
- `upright=True` rotates the empty 90° about X, so the front faces −Y (toward a camera on −Y).

**Common mistakes.**
- **Tiering a shape with holes** *(fixed 20 Nov)*. Tiers used only `outer_polys[0]`, so holes were dropped and a ring tier filled its hole. They now scale every polygon; `tests/blender_test_geometry.py` checks that a ring tier keeps its hole.
- **Scaling an asymmetric outline.** Tiers now scale about the area centroid (a vertex average drifts toward densely sampled curves), but scaling is still not an inset. On asymmetric or deeply concave outlines a scaled tier can cross the base edge, so use a true inset (offset) outline for those (practice note, unsourced).
- **Leaving the back plain.** Until 20 Nov tiers stacked only on the front, so an emblem that turned past 90° showed a plain back plate; `back_tiers=True` (now the default) mirrors them. The Director: "The rear of the emblem must be professionally modeled" (`audit/STARBOY_AUDIT.md:121`). STARBOY's back "was never designed" (`:608`). Mirror the tiers to the rear (negative `z_offset`), or keep the camera in front.
- **Expecting the checker to catch overlaps between parts.** Integrity checks run per object, so they cannot see overlaps between the base and a tier.

**How to test.** Every part goes through `MI.evaluate(MI.check(p))`, as in `demo_metal_emblem.py:57-64`, which writes `qc_geometry_<part>.json/.md` and `qc_geometry_summary.json`. Run:
`blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_metal_emblem.py -- --out OUT [--render 1 --stage motion]`

**References.** M1 (Bevel). M2 Solidify, https://docs.blender.org/manual/en/3.6/modeling/modifiers/generate/solidify.html (3.6), as an alternative for thin shells.

**Needs Director approval.** Tier count, step depth and tier shape are design decisions about the mark and must be approved by the brand owner. The 0.66 scale factor is a demo value, not a rule.

---

## 5. Scale: build in metres, judge in pixels

**Principle.** Build at real size in metres (`bl.reset` sets METRIC). A bevel, tier step or relief that projects to a pixel or two cannot read however well it is modelled.

**When to use.** Before choosing `depth`, `bevel_frac` or `tiers`, and again whenever the lens, the distance or the delivery resolution changes.

**Steps.**
- The pixels per metre at distance *d* are `res_x × focal_mm / (sensor_mm × d)`. This is derived from the HFOV formula in SOURCES C1.
- Example from `demo_metal_emblem.py`: a 70 mm lens on a 36 mm sensor, with the emblem 4.4 m away, gives ≈ 848 px/m at 1920 px wide.
  - The 0.025 m bevel is ≈ 21 px at 1920 px but only ≈ 5 px at the 480 px motion stage.
  - The 0.03 m tier step is ≈ 25 px at 1920 px.
- Check every feature at the stage where it will be judged.

**Common mistakes.**
- **Features too small to resolve.** STARBOY's rear braid was 0.9 units deep on a 600-unit ring, which is 0.44 px at 640×360 (`audit/STARBOY_AUDIT.md:613`). The audit proposes that every designed feature be at least 3 px deep in projection at the delivery resolution (`:623`). Treat that as a proposed floor, not a verified one.
- **Non-metric scene units.** STARBOY planned at 1 unit = 10 m (`audit/STARBOY_AUDIT.md:237`), which made speeds hard to reason about ("about 41 m/s at the plan's scale", `:155`).
- **Scaling the object instead of the outline.** GEO-SCALE warns; bevel widths and measurements no longer mean what they say.

**How to test.** GEO-SCALE (warn) reports unapplied scale, and the report note prints `dims`. No script converts feature size to pixels yet, so apply the formula above and record the result in the shot notes.

**References.** C1 RED panning (HFOV formula, derived), https://www.reddigitalcinema.com/red-101/camera-panning-speed. C7 Cameras, https://docs.blender.org/manual/en/3.6/render/cameras.html (3.6).

**Needs Director approval.** Whether the relief reads at the delivery resolution on the delivery screen. A render at a lower stage resolution understates fine relief, so judge it on a frame at full size; for frames ≥1920 px that needs the recorded `final` approval (`bl.set_stage`).
