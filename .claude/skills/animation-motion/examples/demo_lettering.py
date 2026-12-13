"""Demo: precision dimensional lettering assembly.

Five bevelled letters (generic word, built-in font) arrive one after another
on arcs that stay mostly in the PICTURE PLANE (they rise from below frame and
swing in from the side; depth travel kept small so the motion reads as
assembly, not as a zoom). Each letter turns 70 deg -> 0 about its vertical
axis, follows a min-jerk guide through a damped spring (lag + ~1.2 % overshoot of travel, computed)
and lands EXACTLY on its layout position (error < 1e-5). Accelerando stagger
builds momentum toward the lock-up; the word holds still at the end.

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_lettering.py -- --out OUT [--render 1 --stage motion]
QC:   python3 ../scripts/motion_qc.py OUT/track.json --out OUT/qc_motion --points OUT/points.npz --order L0,L1,L2,L3,L4
"""
import pathlib
import sys

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(_HERE.parent.parent / "scripts"))

import math  # noqa: E402

import mathutils  # noqa: E402

import lettering as LT  # noqa: E402
import motion_plan as MP  # noqa: E402
from starframe import bl, demo  # noqa: E402

WORD = "FRAME"
END = 96


def build(a):
    bl.reset(fps=24, frame_start=1, frame_end=END)
    bl.world(color=(0.006, 0.006, 0.009))
    gold = bl.gold("Gold", roughness=0.24)
    word = LT.text_mesh(WORD, size=0.9, extrude=0.07, bevel=0.012, spacing=1.18)  # at 1.0 the final R/A bevels touched (0.05 mm, LAYOUT-CLEARANCE)
    word.rotation_euler = (math.radians(90), 0, 0)   # stand the word up, facing -Y
    word.location = (0, 0, 1.0)
    import bpy
    bpy.context.view_layer.update()
    letters = LT.split_letters(word)
    for o, _ in letters:
        bl.assign(o, gold)
    floor = bl.plane("Floor", 20)
    bl.assign(floor, bl.principled("Floor", base=(0.015, 0.015, 0.02), roughness=0.3))
    bl.area_light("Soft", 300, (-1.5, -3.5, 3.0), (0, 0, 1.3), size=3, size_y=1.2)
    bl.area_light("StripL", 180, (-2.6, -1.0, 1.5), (0, 0, 1.3), size=0.12, size_y=3)
    bl.area_light("StripR", 180, (2.6, -1.2, 1.6), (0, 0, 1.3), size=0.12, size_y=3)
    bl.add_camera("Camera", lens=50, location=(0, -6.2, 1.45), target=(0, 0, 1.38))
    frames = list(range(1, END + 1))
    starts = MP.stagger(len(letters), 6, 12, rhythm="accelerando", accel=0.8)
    targets = {}
    for i, ((o, final), f0) in enumerate(zip(letters, starts)):
        side = -1 if i < len(letters) / 2 else 1
        start = (final[0] + side * 0.9, final[1] - 0.35, final[2] - 1.2)   # below frame, small depth offset
        path = MP.quad_arc(start, final, lift=(side * 0.35, 0.0, 0.1))
        prog = MP.arrival(frames, f0, f0 + 26, lambda u: u, overshoot_omega=13.0, zeta=0.55)

        def st(f, path=path, prog=prog):
            p = prog[f]
            u = min(max(p, 0.0), 1.0)
            loc = mathutils.Vector(path(u))
            if p > 1.0:   # overshoot continues along the final tangent
                tan = mathutils.Vector(path(1.0)) - mathutils.Vector(path(0.98))
                loc += tan.normalized() * (p - 1.0) * 0.4
            return {"loc": tuple(loc), "rot": (math.radians(90), 0, math.radians(70 * (1 - p)))}
        bl.bake(o, frames, st)
        m = mathutils.Matrix.Translation(final) @ mathutils.Euler((math.radians(90), 0, 0)).to_matrix().to_4x4()
        targets[o.name] = [v for row in m for v in row]
    names = [o.name for o, _ in letters]
    return {"name": "lettering", "track": ["Camera"] + names, "points": names, "frames": frames,
            "extra": {"targets": targets, "starts": starts}}


demo.main(build)
