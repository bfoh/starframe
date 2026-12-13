"""Demo: clean metallic emblem (star + ring), bevelled, tiered, validated.

Generic shapes only (no client mark). Builds the emblem with
emblem_builder, checks every part with mesh_integrity, and renders a slow
turntable (the object turns, the camera holds) so the bevel highlights can
be judged in motion: 20 deg over 2 s, cruise profile.

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_metal_emblem.py -- --out OUT [--render 1 --stage motion]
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

import bpy  # noqa: E402

import emblem_builder as EB  # noqa: E402
import mesh_integrity as MI  # noqa: E402
from starframe import bl, demo, shapes  # noqa: E402
from starframe import easing as E  # noqa: E402


def build(a):
    bl.reset(fps=24, frame_start=1, frame_end=48)
    bl.world(color=(0.004, 0.004, 0.006), strength=1.0)
    gold = bl.gold("Gold", roughness=0.2)
    root, parts = EB.emblem("Star", [shapes.star(5, 0.5, 0.21)], depth=0.06, bevel_frac=0.025,
                            tiers=((0.66, 0.03),), mat=gold)
    ring_root, ring_parts = EB.emblem("Ring", shapes.ring(0.72, 0.62, 128), depth=0.05, bevel_frac=0.012,
                                      tiers=(), mat=gold)
    pivot = bl.add_empty("Pivot", (0, 0, 1.2))
    for r in (root, ring_root):
        r.parent = pivot
        r.location = (0, 0, 0)
    # light the metal with large shaped sources (what it reflects IS its look)
    bl.area_light("Softbox", 350, (-2.2, -3.0, 2.8), (0, 0, 1.2), size=2.5, size_y=1.5)
    bl.area_light("StripL", 180, (-1.6, -0.6, 1.3), (0, 0, 1.2), size=0.15, size_y=3.0)
    bl.area_light("StripR", 180, (1.7, -0.4, 1.4), (0, 0, 1.2), size=0.15, size_y=3.0)
    bl.area_light("Top", 120, (0, -0.8, 3.4), (0, 0, 1.2), size=1.5)
    floor = bl.plane("Floor", 30)
    bl.assign(floor, bl.principled("FloorMat", base=(0.02, 0.02, 0.025), roughness=0.35))
    bl.add_camera("Camera", lens=70, location=(0, -4.4, 1.35), target=(0, 0, 1.2))
    frames = range(1, 49)
    curve = E.cruise_profile(0.3, 0.3)
    bl.bake(pivot, frames, lambda f: {"rot": (0, 0, math.radians(-10 + 20 * curve((f - 1) / 47)))})

    # integrity of every solid (evaluated mesh incl. bevel)
    bpy.context.view_layer.update()
    results = []
    for p in parts + ring_parts:
        r = MI.check(p)
        rep = MI.evaluate(r)
        results.append({"object": p.name, "passed": rep.passed, **{k: r[k] for k in (
            "non_manifold_edges", "self_intersections", "hard_edge_length_frac", "duplicate_verts",
            "winding_conflicts", "signed_volume")}})
        rep.write(os.path.join(a.out, f"qc_geometry_{p.name}"))
    with open(os.path.join(a.out, "qc_geometry_summary.json"), "w") as f:
        json.dump(results, f, indent=1)
    print("GEOMETRY", json.dumps(results))
    return {"name": "metal_emblem", "track": ["Camera", "Pivot"], "frames": frames}


demo.main(build)
