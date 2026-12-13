"""Blender test for the supplement-C rigs on a SYNTHETIC logo (no client
material). Geometry and keyframes only, plus four tiny inspection renders.

    blender36 -b --factory-startup --python-exit-code 1 --python .claude/skills/studio-identity-typography/tests/blender_test_benchmark_rigs.py

  - logo_to_3d.build (rim-only bevel + clean-up): no degenerate faces and no
    doubled vertices on a ring, a bar and a sharp-cornered star
  - letter_arrival plan + bake: every letter is EXACTLY on its target at its
    lock frame and never moves afterwards; the last 10 % of each path comes
    down (z decreasing), not along the view axis
  - emblem_reveal.turntable ends exactly at yaw 0 (the lock-up)
  - emblem_reveal.inspection: the orthographic class views show the subject
    (regression: a quaternion-mode camera rendered empty views) and the scene
    camera, denoising and motion blur are restored afterwards
Exits 1 if any expectation fails.
"""
import math
import pathlib
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve()
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
sys.path.insert(0, str(HERE.parents[2] / "3d-modeling-materials" / "scripts"))

import bpy  # noqa: E402
import numpy as np  # noqa: E402

import emblem_reveal as ER  # noqa: E402
import letter_arrival as LA  # noqa: E402
import logo_to_3d as L3  # noqa: E402
import mesh_integrity as MI  # noqa: E402
from starframe import bl, shapes  # noqa: E402

fails = []


def expect(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else f"  {detail}"))
    if not cond:
        fails.append(name)


def star(cx, cy, r0, r1, n=5):
    return [[(cx + (r1 if k % 2 == 0 else r0) * math.cos(math.pi / 2 + k * math.pi / n),
              cy + (r1 if k % 2 == 0 else r0) * math.sin(math.pi / 2 + k * math.pi / n)) for k in range(2 * n)]]


ring = [[(x - 0.8, y) for x, y in poly] for poly in shapes.ring(0.30, 0.20, 96)]
data = {"height_m": 1.0, "frame_width_m": 2.6, "image_size": [1040, 585],
        "glyphs": [{"polys": ring}, {"polys": [[(0.3, -0.25), (0.5, -0.25), (0.5, 0.25), (0.3, 0.25)]]},
                   {"polys": star(0.9, 0.0, 0.08, 0.25)}]}

# --- geometry
bl.reset(fps=24, frame_start=1, frame_end=80)
objs = L3.build(data, depth_frac=0.04, z_center=1.0)
bad = {}
for o in objs:
    r = MI.check(o)
    if r["degenerate_faces"] or r["duplicate_verts"]:
        bad[o.name] = (r["degenerate_faces"], r["duplicate_verts"])
expect("rim-only bevel + clean: no degenerate faces, no doubled vertices", not bad, bad)

# --- letter arrival
frames = list(range(1, 81))
finals = {o.name: o.matrix_world.translation.copy() for o in objs}
plan = LA.plan_word(objs, start_frame=5, interval=6, travel=30, depth=0.5, lateral=0.4, lift=0.05, seat=0.04)
LA.bake_plan(plan, frames)
sc = bpy.context.scene
worst_lock, worst_drift, not_down = 0.0, 0.0, []
for o in objs:
    p = plan[o.name]
    f1 = int(round(p["f1"]))
    sc.frame_set(f1)
    worst_lock = max(worst_lock, (o.matrix_world.translation - finals[o.name]).length)
    for f in (f1 + 1, 80):
        sc.frame_set(f)
        worst_drift = max(worst_drift, (o.matrix_world.translation - finals[o.name]).length)
    sc.frame_set(int(round(p["f1"] - 0.1 * (p["f1"] - p["f0"]))))
    a = o.matrix_world.translation.copy()
    d = finals[o.name] - a
    if d.length > 1e-9 and math.degrees(math.acos(max(-1, min(1, -d.z / d.length)))) > 35:
        not_down.append(o.name)
expect("letters seated exactly at their lock frame", worst_lock < 1e-6, worst_lock)
expect("no drift after lock", worst_drift < 1e-6, worst_drift)
expect("last 10 % of every path comes down onto the seat", not not_down, not_down)

# --- ray approach (v4): start on the lock-up camera ray through the final position; on screen
# the letter grows in place and never sinks below its seat (the v4 build first dipped 0.048 m)
import mathutils  # noqa: E402
cam = mathutils.Vector((0.3, -5.0, 1.4))
for o in objs:          # reset to the lock-up
    o.animation_data_clear()
    o.location = finals[o.name]
bpy.context.view_layer.update()      # plan_word reads matrix_world
plan = LA.plan_word(objs, start_frame=5, interval=6, travel=30, depth=2.0, lateral=0.0, lift=0.0, seat=0.04,
                    approach="ray", cam=tuple(cam))
off_ray, dips, locks = 0.0, 0.0, 0.0
for o in objs:
    p = plan[o.name]
    s0, fin = mathutils.Vector(p["start_loc"]), finals[o.name]
    off_ray = max(off_ray, (s0 - cam).normalized().cross((fin - cam).normalized()).length)
LA.bake_plan(plan, frames)
for o in objs:
    fin = finals[o.name]
    df = (fin - cam).length
    for f in frames:
        sc.frame_set(f)
        q = o.matrix_world.translation
        # elevation of the letter's origin seen from cam, in metres at the seat distance
        el = (q.z - cam.z) / max(1e-6, (q.y - cam.y)) - (fin.z - cam.z) / (fin.y - cam.y)
        dips = min(dips, el * (fin.y - cam.y))
    locks = max(locks, (o.matrix_world.translation - fin).length)
expect("ray approach: every start lies on the camera ray through its final position", off_ray < 1e-6, off_ray)
expect("ray approach: never below its seat as seen from the camera", dips >= -2e-4, dips)
expect("ray approach: seated exactly at the end", locks < 1e-6, locks)

# --- ray approach with a MOVING camera (v5): the depth runs along the ray from the camera's
# position at each frame, so the letter keeps its place relative to its seat on screen
for o in objs:
    o.animation_data_clear()
    o.location = finals[o.name]
bpy.context.view_layer.update()
cam_locs = {f: (0.3 + 0.8 * (1 - f / 80.0), -5.0 - 0.8 * (1 - f / 80.0), 1.4 + 0.3 * (1 - f / 80.0)) for f in frames}
plan = LA.plan_word(objs, start_frame=5, interval=6, travel=30, depth=2.0, lateral=0.0, lift=0.0, seat=0.0,
                    approach="ray", cam=cam_locs[80])
LA.bake_plan(plan, frames, cam_locs=cam_locs)
worst_off = 0.0
for f in frames:
    sc.frame_set(f)
    c = mathutils.Vector(cam_locs[f])
    for o in objs:
        fin = finals[o.name]
        worst_off = max(worst_off, (o.matrix_world.translation - c).normalized().cross((fin - c).normalized()).length)
expect("moving camera: every letter stays on the CURRENT camera's ray through its seat", worst_off < 1e-6, worst_off)

# --- light_up: per-object darkness keyed 0 -> 1; other users of the material stay lit
mat = bl.principled("LU", base=(0.8, 0.8, 0.8))
other = objs[0].copy()
other.data = objs[0].data.copy()
bpy.context.collection.objects.link(other)
for o in objs + [other]:
    o.data.materials.clear()
    o.data.materials.append(mat)
vis = LA.light_up([mat], {objs[0].name: (10, 22)}, frames)
sc.frame_set(10)
v10 = objs[0]["sf_vis"]
sc.frame_set(22)
v22 = objs[0]["sf_vis"]
nodes = {n.type for n in mat.node_tree.nodes}
expect("light_up: keyed 0 at the start, 1 at the end", abs(v10) < 1e-6 and abs(v22 - 1) < 1e-6, (v10, v22))
expect("light_up: other users of the material stay lit", abs(other["sf_vis"] - 1.0) < 1e-6, other.get("sf_vis"))
expect("light_up: mix with black wired into the material", {"ATTRIBUTE", "MIX_SHADER", "EMISSION"} <= nodes, nodes)
expect("light_up: exported visibility matches", abs(vis[objs[0].name][21] - 1.0) < 1e-6 and vis[objs[0].name][0] == 0.0)

# --- turntable + inspection
bl.reset(fps=24, frame_start=1, frame_end=48)
parts = ER.build_parts(data, {"ring": 0, "bar": 1, "star": 2}, {"ring": 0.06, "bar": 0.04, "star": 0.05})
ol = list(parts.values())
piv, bounds = ER.pivot(ol)
ER.turntable(piv, list(range(1, 49)), 1, 40, yaw_from=-110.0)
sc = bpy.context.scene
sc.frame_set(48)
expect("turntable ends exactly at yaw 0", abs(piv.rotation_euler.z) < 1e-9, piv.rotation_euler.z)
cam = bl.add_camera("Camera")
sc.cycles.use_denoising, sc.render.use_motion_blur = True, True
with tempfile.TemporaryDirectory() as d:
    paths = ER.inspection(ol, piv, bounds, d, yaws=(0, 35, 90, 180), res=(160, 90), mode="classes")
    cov = {}
    for y, p in paths.items():
        img = bpy.data.images.load(p)
        px = np.array(img.pixels[:], dtype=np.float32).reshape(-1, 4)
        cov[y] = float(((px[:, 3] > 0.5) & (px[:, :3].max(axis=1) > 0.2)).mean())
        bpy.data.images.remove(img)
expect("inspection views show the subject (0.1-95 % coverage)", all(0.001 <= c <= 0.95 for c in cov.values()), cov)
expect("scene camera restored", sc.camera == cam, sc.camera.name if sc.camera else None)
expect("denoising and motion blur restored", sc.cycles.use_denoising and sc.render.use_motion_blur)

print(f"{len(fails)} failed")
sys.exit(1 if fails else 0)
