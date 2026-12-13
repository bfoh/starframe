"""Blender test (geometry only, nothing rendered): logo build + lock-up camera.

    blender36 -b --factory-startup --python-exit-code 1 --python .claude/skills/studio-identity-typography/tests/blender_test_lockup_geometry.py

  - build(): every glyph's front face lies on the plane y = 0 and reproduces
    the source polygon's vertices (within 1e-6 m)
  - holes survive as holes (front-face vertex count includes the hole)
  - frame_final(persp): the front plane fills exactly frame_width_m
  - ray_align(): every back vertex projects onto the same image point as a
    front point through the lock-up camera (within 1e-6 of the image width),
    i.e. side walls are invisible at the lock-up lens
Exits 1 if any expectation fails.
"""
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve()
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
for _s in HERE.parents[2].glob("3d-modeling-materials/scripts"):
    sys.path.insert(0, str(_s))

import bpy  # noqa: E402
import mathutils  # noqa: E402

import logo_to_3d as L3  # noqa: E402
from starframe import bl, shapes  # noqa: E402

fails = []


def expect(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else f"  {detail}"))
    if not cond:
        fails.append(name)


bl.reset()
ring = shapes.ring(0.30, 0.20, 64)
ring = [[(x - 0.8, y) for x, y in poly] for poly in ring]
bar = [[(0.3, -0.25), (0.9, -0.25), (0.9, 0.25), (0.3, 0.25)]]
data = {"height_m": 1.0, "frame_width_m": 2.6, "image_size": [1040, 585],
        "glyphs": [{"polys": ring}, {"polys": bar}]}

objs = L3.build(data, depth_frac=0.04, bevel_frac=0.0)
dg = bpy.context.evaluated_depsgraph_get()


def world_verts(o):
    return [o.matrix_world @ v.co for v in o.data.vertices]


front = [w for o in objs for w in world_verts(o) if abs(w.y) < 1e-6]
back = [w for o in objs for w in world_verts(o) if w.y > 1e-6]
expect("front faces on y = 0 and back faces behind", len(front) > 0 and len(back) > 0, (len(front), len(back)))
src = [(x, y + 1.0) for g in data["glyphs"] for poly in g["polys"] for x, y in poly]
err = max(min(math.hypot(w.x - sx, w.z - sz) for w in front) for sx, sz in src)
expect("front outline reproduces every source vertex (<= 1e-6 m)", err <= 1e-6, f"max error {err:.2e} m")
ring_front_r = [math.hypot(w.x + 0.8, w.z - 1.0) for w in world_verts(objs[0]) if abs(w.y) < 1e-6]
expect("ring keeps its hole (front vertices at r = 0.20)", min(ring_front_r) < 0.2001 and min(ring_front_r) > 0.1999,
       f"min r {min(ring_front_r):.4f}")

cam = bl.add_camera("Cam", lens=85)
lens = 85.0
L3.frame_final(cam, data, mode="persp", lens=lens, z_center=1.0)
bpy.context.view_layer.update()
d = L3.lockup_distance(data, "persp", lens)
half_w = math.tan(math.atan(36.0 / (2 * lens))) * d
expect("persp lock-up frames exactly frame_width_m at the front plane", abs(2 * half_w - data["frame_width_m"]) < 1e-9,
       2 * half_w)
expect("camera at (0, -d, z_center)", (cam.location - mathutils.Vector((0, -d, 1.0))).length < 1e-9, tuple(cam.location))


def image_x(w):
    # pinhole through the lock-up camera; image coords in units of the front plane
    return (w.x * d / (d + w.y), 1.0 + (w.z - 1.0) * d / (d + w.y))


before = [(o.name, i, (o.matrix_world @ v.co).copy()) for o in objs for i, v in enumerate(o.data.vertices)
          if abs((o.matrix_world @ v.co).y) < 1e-6]
L3.ray_align(objs, data, lens=lens, depth_frac=0.04, z_center=1.0)
front_pts = [image_x(w) for o in objs for w in world_verts(o) if abs(w.y) < 1e-6]
back_pts = [image_x(w) for o in objs for w in world_verts(o) if w.y > 1e-6]
worst = max(min(math.hypot(bx - fx, bz - fz) for fx, fz in front_pts) for bx, bz in back_pts)
expect("ray-aligned back vertices hide behind the front outline (<= 1e-6 x frame)", worst / data["frame_width_m"] <= 1e-6,
       f"worst {worst:.2e} m")
moved = max((bpy.data.objects[n].matrix_world @ bpy.data.objects[n].data.vertices[i].co - w0).length
            for n, i, w0 in before)
expect("ray_align left the front face untouched (<= 1e-6 m)", moved <= 1e-6, f"moved {moved:.2e} m")

print(f"blender_test_lockup_geometry: {len(fails)} failed")
sys.exit(1 if fails else 0)
