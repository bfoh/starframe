"""Demo: wordmark assembly that ends EXACTLY on the approved lock-up.

The lock-up frame is the plan's anchor; every path is solved backwards from
the final glyph matrices, and the camera holds the final framing
(logo_to_3d.frame_final at opt lens=, default 135 mm) with ray-aligned
extrusion (logo_to_3d.ray_align), so the last frame IS the 2D logo's
silhouette while the letters have real depth in motion. Three arrival types,
chosen from the logo's own geometry:
  container  a glyph whose box contains another (the ring around the star):
             arrives along the view axis from behind, moving from frame 1, so
             it can never sweep through what it encloses
  nested     a glyph inside a container (the star): rises into place from
             below the frame BEFORE the container reaches its depth.
             v1 raised it through the ring band in the same plane: 1.18 mm
             clearance, a collision the QC caught (20 Nov 2026)
  letters    rise from below the frame edge (fully off-frame at the start, no
             static pre-roll), turning 60 deg to face front, accelerando
             stagger in reading order
All arrivals are critically damped (zeta 1.0): neighbours are millimetres
apart in the lock-up, and an overshoot would collide.

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_wordmark_assembly.py -- --out OUT --opt logo=LOGO.json [--opt lens=135] [--render 1 --stage motion]
QC:   python3 ../../animation-motion/scripts/motion_qc.py OUT/track.json --out OUT/qc_motion --points OUT/points.npz
      python3 ../scripts/silhouette_compare.py REF.png OUT/final_mask.png --out OUT/qc_silhouette
"""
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
sys.path.insert(0, str(_HERE.parents[2] / "cinematic-lighting-vfx" / "scripts"))
sys.path.insert(0, str(_HERE.parents[2] / "animation-motion" / "scripts"))

import mathutils  # noqa: E402

import lighting_rigs as LR  # noqa: E402
import logo_to_3d as L3  # noqa: E402
import motion_plan as MP  # noqa: E402
from starframe import bl, demo  # noqa: E402

END = 120
Z_CENTER = 1.0


def _inside(a, b, pad=0.0):
    return a[0] >= b[0] - pad and a[1] >= b[1] - pad and a[2] <= b[2] + pad and a[3] <= b[3] + pad


def roles(data):
    bb = [g["bbox_px"] for g in data["glyphs"]]
    n = len(bb)
    nested = {i for i in range(n) for j in range(n) if i != j and _inside(bb[i], bb[j])}
    containers = {j for i in nested for j in range(n) if i != j and _inside(bb[i], bb[j])}
    return ["container" if i in containers else "nested" if i in nested else "letter" for i in range(n)]


def build(a):
    data = L3.load(a.opts["logo"])
    lens = float(a.opts.get("lens", 135))
    bl.reset(fps=24, frame_start=1, frame_end=END)
    bl.world(color=(0.004, 0.004, 0.006))
    gold = bl.gold("Gold", roughness=0.22)
    glyphs = L3.build(data, mat=gold, z_center=Z_CENTER)
    if a.opts.get("align", "rays") == "rays":     # exact lock-up silhouette at this lens
        L3.ray_align(glyphs, data, lens=lens, z_center=Z_CENTER)
    LR.metal_studio((0, 0, Z_CENTER), scale=1.4)
    cam = bl.add_camera("Camera")
    L3.frame_final(cam, data, "persp", lens, z_center=Z_CENTER)
    finals = L3.final_matrices(glyphs)
    frames = list(range(1, END + 1))
    H, s = data["height_m"], data["metres_per_px"]
    frame_bottom = Z_CENTER - H / 2
    role = roles(data)
    letters = [i for i, r in enumerate(role) if r == "letter"]
    l_starts = dict(zip(letters, MP.stagger(len(letters), 26, 7, rhythm="accelerando", accel=0.88)))
    plan = {}
    for i, g in enumerate(glyphs):
        M = mathutils.Matrix([finals[g.name][k:k + 4] for k in range(0, 16, 4)])  # row-major 4x4
        loc_f, rot_f = M.to_translation(), M.to_quaternion()
        y0, y1 = data["glyphs"][i]["bbox_px"][1], data["glyphs"][i]["bbox_px"][3]
        half_h = 0.5 * (y1 - y0) * s
        drop = (loc_f.z - frame_bottom) + half_h + 0.03 * H          # fully below the frame edge
        if role[i] == "container":
            f0, f1, turn = 1, 46, 30.0
            start = loc_f + mathutils.Vector((0.0, 2.5 * H, 0.0))      # behind, on the view axis
            lift = (0.0, 0.0, 0.0)
        elif role[i] == "nested":
            f0, f1, turn = 4, 32, 60.0
            start = loc_f + mathutils.Vector((0.0, 0.0, -drop))
            lift = (-0.06 * H, 0.0, 0.0)
        else:
            f0 = l_starts[i]
            f1, turn = f0 + 26, 60.0
            start = loc_f + mathutils.Vector((0.0, 0.0, -drop))
            lift = (-0.04 * H, 0.0, 0.0)
        path = MP.quad_arc(tuple(start), tuple(loc_f), lift=lift)
        prog = MP.arrival(frames, f0, f1, lambda u: u, overshoot_omega=11.0, zeta=1.0)
        plan[g.name] = {"role": role[i], "start": f0, "lock": f1}

        def st(f, path=path, prog=prog, rot_f=rot_f, turn=turn):
            p = min(1.0, prog[f])
            q = mathutils.Quaternion((0, 0, 1), math.radians(turn * (1 - p)))
            return {"loc": path(p), "rot": q @ rot_f}
        bl.bake(g, frames, st)
    names = [g.name for g in glyphs]

    def after_stage(args):
        L3.frame_final(cam, data, "persp", lens, z_center=Z_CENTER)

    def post(args):
        import bpy
        bpy.context.scene.frame_set(END)
        LR.render_mask(names, os.path.join(args.out, "final_mask.png"))
    return {"name": "wordmark_assembly", "track": ["Camera"] + names, "points": names, "frames": frames,
            "extra": {"targets": finals, "plan": plan, "lens_mm": lens}, "after_stage": after_stage,
            "post_render": post}


demo.main(build)
