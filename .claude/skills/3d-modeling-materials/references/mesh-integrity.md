# Mesh integrity: what each GEO-* check measures and how to fix it

`mesh_integrity.check(obj)` measures the evaluated mesh (modifiers applied, world space). `evaluate(res)` turns those measurements into GEO-* checks that pass or fail.
This file covers how each defect arises in this pipeline and how to fix it. Run the checks on every part before lighting it, and on every rebuild.
A PASS only means the mesh is clean. It says nothing about whether the model is good.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026)
> - **Curve-to-mesh conversion.** The filled, extruded curve converted to caps that were not welded to the walls. The checker saw duplicate vertices, open edges and Bevel self-intersections. Since `bl.to_mesh` started welding by default (`remove_doubles` 1e-6 m plus `recalc_face_normals`), every emblem part PASSES.
> - **`demo_bevel_topology`:**
>   - A_no_bevel fails only GEO-BEVEL-HIGHLIGHT (0.505 > 0.05).
>   - B (bevelled) passes every check.
>   - C_broken fails GEO-MANIFOLD, GEO-DOUBLES, GEO-WINDING, GEO-SELF-INTERSECT and GEO-BEVEL-HIGHLIGHT.
>   - C_broken does **not** fail GEO-VOLUME-SIGN, GEO-LOOSE or GEO-DEGENERATE: its injected defects do not create those.

Script: `${CLAUDE_SKILL_DIR}/scripts/mesh_integrity.py`. Reports are written through `starframe.report.Report`, one `.json` and one `.md` per object, and every check is labelled MEASURED.

---

## 1. Running the checker

**Principle.** The checker measures the mesh as it renders: the evaluated mesh with modifiers applied, transformed to world space (`mesh_integrity.py:43-54`). A Bevel that self-intersects only after evaluation is therefore caught.

**When to use.** After building any solid, after any bmesh edit, after booleans, and before handing a part to lighting.

**Steps.**
- **Module use, inside Blender:**
  ```python
  import mesh_integrity as MI
  res = MI.check(obj, hard_angle_deg=60.0, max_intersection_pairs=200000)
  rep = MI.evaluate(res, closed=True, max_hard_frac=0.05)
  rep.write("OUT/qc_geometry_" + obj.name)
  assert rep.passed
  ```
- **CLI, on a saved .blend:**
  `blender36 -b SCENE.blend --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/scripts/mesh_integrity.py -- --objects Star_base,Star_tier1 --out OUT/qc_geo [--open] [--max-hard-frac 0.05]`
  - It writes `OUT/qc_geo_<object>.json/.md` and `OUT/qc_geo_raw.json`, and exits 1 if any object fails.
  - Use `--open` for open surfaces such as planes or water sheets. It skips GEO-MANIFOLD and GEO-VOLUME-SIGN.
  - (The module docstring used to show `[--closed]`; it now matches the real flag `--open`.)
- **Positive control.** A checker is trusted only if a known-broken mesh fails it. Run the demo:
  `blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_bevel_topology.py -- --out OUT [--render 1 --stage lookdev]`
  It must reproduce the A/B/C results above (`OUT/qc_geometry_summary.json`). HOME MADE's reusable character checks follow the same "positive controls" pattern (`audit/HOMEMADE_AUDIT.md:592`).

**References.** M7 bmesh, https://docs.blender.org/api/3.6/bmesh.html. M8 bmesh.types, https://docs.blender.org/api/3.6/bmesh.types.html. M9 mathutils.bvhtree, https://docs.blender.org/api/3.6/mathutils.bvhtree.html. All are the 3.6 API.

---

## 2. The checks

The table lists each ID with the measured key, the rule, the severity and what the check is for. Thresholds come from `RULES` and `evaluate()` (`mesh_integrity.py:138-163`).

| ID | Measured (key) | Rule | Sev. | Why (script text) |
|---|---|---|---|---|
| GEO-MANIFOLD | `non_manifold_edges`: edges with ≠ 2 faces | == 0 (closed only) | fail | closed solids must be watertight |
| GEO-LOOSE | `loose_verts`: vertices with no edge | == 0 | fail | stray vertices break bounds, origins, exports |
| GEO-DEGENERATE | `degenerate_faces`: area < 1e-10 m² | == 0 | fail | zero-area faces shade black, break bevels |
| GEO-DOUBLES | `duplicate_verts`: `bmesh.ops.find_doubles` at 1e-6 m | == 0 | fail | doubled vertices = seams that catch light as cracks |
| GEO-WINDING | `winding_conflicts`: manifold edges whose two faces traverse the edge in the same direction | == 0 | fail | inconsistent normals flip shading across an edge |
| GEO-SELF-INTERSECT | `self_intersections`: BVH-overlapping face pairs that share no vertex | == 0 | fail | interpenetrating faces flicker and bevel badly |
| GEO-VOLUME-SIGN | `signed_volume` (divergence theorem, fan-triangulated) | > 0 (closed only) | fail | negative = normals point inward |
| GEO-SCALE | `unapplied_scale`: any object scale ≠ 1 | == False | warn | apply scale before bevels / measurements |
| GEO-BEVEL-HIGHLIGHT | `hard_edge_length_frac`: share of all edge length whose dihedral angle is > 60° | <= 0.05 (`--max-hard-frac`) | fail | polished metal needs bevels to carry highlights |

The checker also reports several values without a rule:
- `tris`, `ngons` and `zero_length_edges` (< 1e-9 m).
- `boundary_edges` and `loose_edges`.
- `flat_face_frac` and `dominant_axis`, the share of area within 10° of the dominant axis. It flags "flat sheet" geometry, as in the STARBOY ribbon, where "78 % of the ribbon's length lies flat" (`audit/STARBOY_AUDIT.md:595`).
- `dimensions`.

---

## 3. How each defect arises, and the fix

**GEO-MANIFOLD and GEO-DOUBLES**
- **How they arise:**
  - Unwelded curve conversion (measured above).
  - Deleted faces, which leave holes (C_broken face 7).
  - A detached copy of a face lying on top of the original (C_broken face 5), which counts as doubles plus boundary edges.
  - Booleans and internal faces, where three or more faces share an edge (practice note, unsourced).
- **Fix:**
  - Weld: `bl.to_mesh(obj, weld=True)`, or in bmesh `bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)`. The UI equivalent is Merge by Distance (M5).
  - Find what remains with Select Non-Manifold (M6), which works in Vertex or Edge mode only, using Boundaries and Multiple Faces.
  - Then Fill Holes (M5) or delete interior faces (M6 "Interior Faces").

**GEO-WINDING and GEO-VOLUME-SIGN**
- **How they arise:**
  - One flipped face (C_broken face 3).
  - Mirrored or joined parts.
  - Hand-built faces whose vertices are listed in the wrong order.
  - A mesh that is inside out everywhere is not a winding conflict, so it passes WINDING but fails VOLUME-SIGN.
- **Fix:** `bmesh.ops.recalc_face_normals(bm, faces=bm.faces)`, which `bl.to_mesh` already runs. Then re-check the volume sign. It is meaningful only on a closed mesh.

**GEO-SELF-INTERSECT**
- **How it arises:**
  - Two parts merged into one object that pass through each other (the C_broken slab).
  - A Bevel wider than the geometry allows.
  - An unwelded seam. Faces that meet at coincident but separate vertices share no vertex, so the check counts them as intersecting. This is why the unwelded curve conversion also reported self-intersections (derived from `mesh_integrity.py:93-104`).
- **Fix:**
  - Weld first.
  - Keep `use_clamp_overlap=True` on the Bevel (`emblem_builder.py:55`), or reduce its width.
  - Keep separate parts as separate objects.
  - Only the first 200,000 BVH pairs are examined (`max_intersection_pairs`). On very dense meshes, raise the limit or the check can under-report.

**GEO-DEGENERATE and GEO-LOOSE**
- **How they arise:** zero-length edges after welding, collapsed bevel segments, and stray vertices left by deletes. These are practice notes, unsourced.
- **Fix:** Degenerate Dissolve and Delete Loose (M5). In script, the bmesh ops `dissolve_degenerate` and `delete` are a practice note, unsourced: neither is used or tested in this library.

**GEO-SCALE**
- **How it arises:** scaling an object instead of building it at size. Bevel width, Solidify thickness (M2: "Non-uniform object scale varies the thickness") and texture mapping in object space all stretch with the scale.
- **Fix:** build at size, or apply the scale before adding modifiers.

**GEO-BEVEL-HIGHLIGHT**
- **How it arises:** an extrusion with no bevel, or a Bevel limited so that the 90° edges are excluded.
- **Fix:** see `metal-emblem-modeling.md` §2.
- **Note.** Every edge counts toward the length total. A fully unbevelled solid scores about 0.5 (A = 0.505), and a 3-segment round bevel turns each 90° edge into steps of about 22.5°, under the 60° threshold (derived).

**When writing bmesh fixes:**
- Call `ensure_lookup_table()` before indexing `bm.verts[i]`, and again after adding or removing data (M8).
- Call `bm.free()` when you are done.
- `BVHTree.FromBMesh(bmesh, epsilon=0.0)` is the constructor the checker uses (M9).

**Common mistakes.**
- Running the check on the curve object or the unevaluated mesh. The checker evaluates for you, so pass the object itself.
- Assuming per-object PASS means the assembly is clean. Overlaps between objects (tier against base, rafter against ridge) are never measured.
- Treating `--open` as a way to silence MANIFOLD on a part that should be closed.

**References.**
- M5 Mesh Clean Up, https://docs.blender.org/manual/en/3.6/modeling/meshes/editing/mesh/cleanup.html (3.6).
- M6 Select All by Trait, https://docs.blender.org/manual/en/3.6/modeling/meshes/selecting/all_by_trait.html (3.6).
- M2 Solidify, https://docs.blender.org/manual/en/3.6/modeling/modifiers/generate/solidify.html (3.6).
- M8 and M9 as in §1.

---

## 4. What the checker does not cover

**Principle.** Integrity is necessary, not sufficient. Several known failures in the audits would pass every GEO check.

**Gaps and what to use instead:**
- **Overlap between objects, static or animated.** For animated clearance, export vertex samples with `bl.export_points(path, names, frames, max_pts=300)` and measure the distances.
  - STARBOY used a BVH overlap check (`S/proc_rear_check.py`). Its proposed pass criterion was 0 self-overlaps and 0 unmatched open edges (`audit/STARBOY_AUDIT.md:624`).
- **Relief that is too small to see.** STARBOY's rear braid was 0.44 px deep at 640×360 (`audit/STARBOY_AUDIT.md:613`). Use the pixel formula in `metal-emblem-modeling.md` §5.
- **Thin or flat design.** `flat_face_frac` is reported but has no threshold.
- **Shading quality** (weighted normals, facet mirroring). Judge it on a lookdev still. HOME MADE's "crumpled foil" sides were fixed by smoothing normals, not by a topology fix (`audit/HOMEMADE_AUDIT.md:488`).
- **Geometry rebuilt every frame from Python.** Check several frames, not one (practice note, unsourced). STARBOY rebuilt the sea, soil and spray every frame (`audit/STARBOY_AUDIT.md:260-264`).

**How to test.**
- GEO-* checks per object.
- Clearance from `export_points` for anything that moves near another object.
- A lookdev still for shading.

---

## 5. Needs Director approval

- Whether the model is "professionally modeled". The Director's bar for the STARBOY rear was "Do not show unfinished geometry, exposed construction artifacts or hollow surfaces" (`audit/STARBOY_AUDIT.md:121`), and only a human can judge it at normal speed during a turn.
- Report integrity results separately from visual defects. The Director asked for exactly that: "Report any actual visual defects separately from numerical QC results." (13 Nov, `audit/STARBOY_AUDIT.md:115`).
- AI critic scores never count as approval. Approval is recorded only with a verbatim quote through `film-quality-production/scripts/gate.py approve`.
