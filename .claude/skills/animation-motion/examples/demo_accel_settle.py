"""Demo: controlled acceleration, contact and settling of a heavy object.

A bronze block is lowered onto a plinth. 'good' (default):
  - descent accelerates like a released weight (ease-in, no ease-out: it is
    stopped by the plinth, not by itself),
  - contact on the exact support height (frame 30),
  - the energy goes into a damped rock about the contact edge (3 deg, settles
    in ~0.6 s) with the lowest point pinned to the plinth: weight without
    penetration or hovering.
'bad' (kept as the unsuccessful example):
  - a generic spring overshoot on translation: the block sinks 5.5 cm (measured) INTO the
    plinth and bobs; QC flags MOT-PENETRATION.

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_accel_settle.py -- --out OUT [--opt variant=bad] [--render 1 --stage motion]
QC:   python3 ../scripts/motion_qc.py OUT/track.json --out OUT/qc_motion --objects Block --support-z 1.0 --impact-frames 30
"""
import math
import pathlib
import sys

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

from starframe import bl, demo  # noqa: E402
from starframe import easing as E  # noqa: E402

H, D = 0.5, 0.36      # block height, depth (m)
SUPPORT = 1.0          # plinth top
DROP = 1.4             # start height of the block's base above the plinth
CONTACT = 30           # frame of contact
END = 60


def build(a):
    variant = a.opts.get("variant", "good")
    bl.reset(fps=24, frame_start=1, frame_end=END)
    bl.world(color=(0.03, 0.03, 0.035))
    floor = bl.plane("Floor", 20)
    bl.assign(floor, bl.checker_material(scale=16, c1=(0.2, 0.2, 0.2), c2=(0.16, 0.16, 0.16)))
    plinth = bl.box("Plinth", (1.0, 1.0, SUPPORT), (0, 0, SUPPORT / 2))
    bl.assign(plinth, bl.clay("Stone", 0.5))
    block = bl.box("Block", (0.36, D, H), (0, 0, SUPPORT + DROP + H / 2))
    bl.assign(block, bl.principled("Bronze", base=(0.55, 0.33, 0.16), metallic=1.0, roughness=0.35))
    bl.area_light("Key", 500, (-2.5, -3, 4), (0, 0, 1.3), size=2)
    bl.area_light("Rim", 300, (2, 2.5, 3), (0, 0, 1.4), size=1, size_y=3)
    bl.add_camera("Camera", lens=45, location=(2.2, -4.6, 1.8), target=(0, 0, 1.45))
    frames = range(1, END + 1)
    fps = 24.0
    T = (CONTACT - 1) / fps
    if variant == "bad":
        guide = lambda t: E.min_jerk(t / T)  # noqa: E731
        prog = E.spring_follow(guide, END, fps, omega=9.0, zeta=0.35)

        def st(f):
            p = prog[f - 1]
            return {"loc": (0, 0, SUPPORT + H / 2 + DROP * (1 - p)), "rot": (0, 0, 0)}
    else:
        omega, zeta = 14.0, 0.28   # rock envelope e^(-3.9 t): ~3 visible rocks, gone in ~1 s

        def st(f):
            t = (f - 1) / fps
            if f <= CONTACT:
                p = E.ease_in_power(t / T, 2.0)          # constant acceleration: z ~ t^2
                return {"loc": (0, 0, SUPPORT + H / 2 + DROP * (1 - p)), "rot": (0, 0, 0)}
            tau = t - T
            th = math.radians(3.0) * math.exp(-zeta * omega * tau) * math.sin(omega * math.sqrt(1 - zeta ** 2) * tau)
            if f >= END - 5:                                # land exactly level
                th *= 1 - E.min_jerk((f - (END - 5)) / 5)
            # rock about the bottom edge: keep the lowest corner on the plinth
            z = SUPPORT + (H / 2) * math.cos(th) + (D / 2) * abs(math.sin(th))
            return {"loc": (0, 0, z), "rot": (th, 0, 0)}
    bl.bake(block, frames, st)
    target = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, SUPPORT + H / 2, 0, 0, 0, 1]
    return {"name": f"accel_settle_{variant}", "track": ["Camera", "Block"], "frames": frames,
            "extra": {"targets": {"Block": target}, "support_z": SUPPORT, "impact_frames": [CONTACT]}}


demo.main(build)
