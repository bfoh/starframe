"""Demo: why bevels matter on metal, and what the integrity checker catches.

Three stars under identical light:
  A  raw extrusion, no bevel        -> GEO-BEVEL-HIGHLIGHT fails (reads as a flat plate)
  B  emblem_builder bevel + tier    -> passes every check
  C  deliberately broken mesh       -> duplicate vertices, a flipped face, a hole,
                                       an interpenetrating copy: each must be caught
Renders one still (lookdev stage) so the highlight difference A vs B is visible.

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_bevel_topology.py -- --out OUT [--render 1 --stage lookdev]
"""
import json
import math
import os
import pathlib
import sys

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(_HERE.parent.parent / "scripts"))

import bmesh  # noqa: E402
import bpy  # noqa: E402

import emblem_builder as EB  # noqa: E402
import mesh_integrity as MI  # noqa: E402
from starframe import bl, demo, shapes  # noqa: E402


def broken_star(name, mat):
    """Star solid with four injected defects."""
    o = EB.solid(name, [shapes.star(5, 0.42, 0.18)], 0.06, 0.0, mat=mat, weighted_normals=False)
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bm.faces.ensure_lookup_table()
    # 1) flipped face
    bm.faces[3].normal_flip()
    # 2) hole: delete one side face
    bmesh.ops.delete(bm, geom=[bm.faces[7]], context="FACES_ONLY")
    # 3) duplicate vertices: a detached copy of one side face sitting exactly on top
    bm.faces.ensure_lookup_table()
    f = bm.faces[5]
    nv = [bm.verts.new(v.co) for v in f.verts]
    bm.faces.new(nv)
    # 4) interpenetrating slab through the body
    r = bmesh.ops.create_cube(bm, size=0.12)
    for v in r["verts"]:
        v.co.x += 0.05
        v.co.z += 0.03
    bm.to_mesh(o.data)
    bm.free()
    return o


def build(a):
    bl.reset(fps=24, frame_start=1, frame_end=1)
    bl.world(color=(0.004, 0.004, 0.006))
    gold = bl.gold("Gold", roughness=0.2)
    A = EB.solid("A_no_bevel", [shapes.star(5, 0.42, 0.18)], 0.06, 0.0, mat=gold, weighted_normals=False)
    rootB, partsB = EB.emblem("B_bevelled", [shapes.star(5, 0.42, 0.18)], depth=0.06, bevel_frac=0.025,
                              tiers=((0.66, 0.03),), mat=gold, upright=False)
    C = broken_star("C_broken", gold)
    for obj, x in ((A, -1.0), (rootB, 0.0), (C, 1.0)):
        obj.location = (x, 0, 1.0)
        obj.rotation_euler = (math.radians(90), 0, math.radians(-12))
    bl.area_light("StripL", 260, (-2.0, -1.2, 1.4), (0, 0, 1.0), size=0.15, size_y=3.0)
    bl.area_light("StripR", 200, (2.2, -1.0, 1.5), (0, 0, 1.0), size=0.15, size_y=3.0)
    bl.area_light("Soft", 200, (0, -3, 2.5), (0, 0, 1.0), size=3, size_y=1)
    bl.add_camera("Camera", lens=55, location=(0, -4.6, 1.15), target=(0, 0, 1.0))
    bpy.context.view_layer.update()
    summary = {}
    for o in [A] + partsB + [C]:
        r = MI.check(o)
        rep = MI.evaluate(r)
        rep.write(os.path.join(a.out, f"qc_geometry_{o.name}"))
        summary[o.name] = {"passed": rep.passed,
                           "failed": [c["id"] for c in rep.checks if not c["passed"]],
                           "hard_edge_length_frac": round(r["hard_edge_length_frac"], 4),
                           "duplicate_verts": r["duplicate_verts"], "boundary_edges": r["boundary_edges"],
                           "winding_conflicts": r["winding_conflicts"], "self_intersections": r["self_intersections"]}
    with open(os.path.join(a.out, "qc_geometry_summary.json"), "w") as f:
        json.dump(summary, f, indent=1)
    print("GEOMETRY", json.dumps(summary))
    return {"name": "bevel_topology", "track": [], "frames": [1]}


demo.main(build)
