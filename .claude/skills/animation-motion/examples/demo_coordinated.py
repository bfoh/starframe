"""Demo: coordinated sculptural movement - three arcs assemble one ring.

Principles shown:
- One event, not three animations: arrivals overlap (each starts while the
  previous is still travelling) and the last arrival triggers a shared
  "lock" (all three settle together), the STARBOY Director's "awakening as
  one, not five unrelated symbol animations".
- Assembly in the picture plane: pieces rotate in from the sides about the
  ring's centre axis that faces the camera, so the audience sees the shape
  close (depth share ~0).
- Clearance: pieces never touch before the lock (measured on vertex samples
  every frame; the STARBOY proc_clearance lesson).

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_coordinated.py -- --out OUT [--render 1 --stage motion]
QC:   python3 ../scripts/motion_qc.py OUT/track.json --out OUT/qc_motion --points OUT/points.npz --clearance-until 70 --order Arc0,Arc1,Arc2
"""
import math
import pathlib
import sys

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(_HERE.parent.parent / "scripts"))
sys.path.insert(0, str(_HERE.parents[2] / "3d-modeling-materials" / "scripts"))

import mathutils  # noqa: E402

import emblem_builder as EB  # noqa: E402
import motion_plan as MP  # noqa: E402
from starframe import bl, demo  # noqa: E402

END = 96
CENTER = (0, 0, 1.4)
LOCK = 66  # last piece (start 30) seats at ~frame 64


def arc_poly(r_out, r_in, a0, a1, n=40):
    outer = [(r_out * math.cos(a0 + (a1 - a0) * i / n), r_out * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
    inner = [(r_in * math.cos(a1 - (a1 - a0) * i / n), r_in * math.sin(a1 - (a1 - a0) * i / n)) for i in range(n + 1)]
    return outer + inner


def build(a):
    bl.reset(fps=24, frame_start=1, frame_end=END)
    bl.world(color=(0.006, 0.006, 0.01))
    gold = bl.gold("Gold", roughness=0.22)
    gap = math.radians(1.2)  # visible joint when locked
    pieces = []
    for k in range(3):
        a0 = math.radians(90 + 120 * k) + gap / 2
        a1 = math.radians(90 + 120 * (k + 1)) - gap / 2
        o = EB.solid(f"Arc{k}", [arc_poly(0.8, 0.62, a0, a1)], 0.09, 0.006, mat=gold)
        pieces.append(o)
    bl.area_light("Soft", 320, (-1.8, -3.2, 3), CENTER, size=2.5, size_y=1.5)
    bl.area_light("StripL", 200, (-2.2, -0.8, 1.6), CENTER, size=0.15, size_y=3)
    bl.area_light("StripR", 200, (2.3, -0.9, 1.7), CENTER, size=0.15, size_y=3)
    floor = bl.plane("Floor", 20)
    bl.assign(floor, bl.principled("Floor", base=(0.015, 0.015, 0.02), roughness=0.35))
    bl.add_camera("Camera", lens=50, location=(0, -5.6, 1.45), target=CENTER)
    frames = list(range(1, END + 1))
    starts = [8, 20, 30]
    up = mathutils.Euler((math.radians(90), 0, 0)).to_matrix().to_4x4()
    targets = {}
    for k, (o, f0) in enumerate(zip(pieces, starts)):
        # v1 used alternating spin directions; motion_qc measured a 2.2 mm
        # graze between Arc1 and Arc2 at frame 40. All pieces now turn the
        # same way (a closing iris), so they chase rather than cross.
        spin0 = 110.0                        # degrees about the ring axis (faces camera)
        ang = math.radians(90 + 120 * k + 60)  # each piece starts displaced outward along its own bisector
        shift0 = mathutils.Vector((1.5 * math.cos(ang), 0.0, 1.5 * math.sin(ang)))
        # Critically damped (zeta 1): with 1.2 deg joints, a rotational
        # overshoot of even 1 % (1.1 deg) pushes a piece into its neighbour
        # (v2 measured 3.0 mm at frame 54). Weight comes from the shared
        # LOCK pulse instead: when the last piece seats, all three push
        # 1.5 cm toward the camera and settle back together.
        prog = MP.arrival(frames, f0, f0 + 30, lambda u: u, overshoot_omega=10.0, zeta=1.0)

        def st(f, prog=prog, spin0=spin0, shift0=shift0):
            p = prog[f]
            rot = up @ mathutils.Matrix.Rotation(math.radians(spin0 * (1 - p)), 4, "Z")
            lock = 0.0
            if LOCK <= f <= LOCK + 14:
                x = (f - LOCK) / 14
                lock = -0.015 * 64 * x ** 3 * (1 - x) ** 3   # C2 bump: no acceleration jump at its ends
            loc = mathutils.Vector(CENTER) + shift0 * (1 - p) + mathutils.Vector((0, lock, 0))
            return {"loc": tuple(loc), "rot": rot.to_quaternion()}
        bl.bake(o, frames, st)
        tm = mathutils.Matrix.Translation(CENTER) @ up
        targets[o.name] = [v for row in tm for v in row]
    names = [o.name for o in pieces]
    return {"name": "coordinated", "track": ["Camera"] + names, "points": names, "frames": frames,
            "extra": {"targets": targets, "starts": starts}}


demo.main(build)
