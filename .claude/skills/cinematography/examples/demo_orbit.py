"""Demo: cinematic orbit around a hero object.

Principle: an orbit is a reveal of form. It should (1) start and land at rest
(min-jerk angle), (2) rise slightly so the top planes catch light, (3) close in
a little so the move gains intent, (4) keep the hero inside the safe box with
a level horizon. Default: 28 deg in 5 s (cruise), image-width crossing 7.59 s
(passes the 7 s rule); variant=fast: 100 deg in 3 s at 50 mm, crossing 0.62 s
(the deliberate failure).

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_orbit.py -- --out OUT [--render 1]
QC:   python3 ../scripts/camera_qc.py OUT/track.json --out OUT/qc_camera --ease-ends --subject Emblem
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

import camera_rigs as R  # noqa: E402
from starframe import bl, demo, shapes  # noqa: E402


def build(a):
    bl.reset(fps=24, frame_start=1, frame_end=72)
    bl.world(horizon=(0.05, 0.05, 0.06), zenith=(0.01, 0.01, 0.015))
    g = bl.plane("Ground", 60)
    bl.assign(g, bl.checker_material(scale=30, c1=(0.18, 0.18, 0.18), c2=(0.14, 0.14, 0.14)))
    plinth = bl.cylinder("Plinth", 0.8, 1.0, (0, 0, 0.5), segments=48)
    bl.assign(plinth, bl.clay("Stone", 0.45))
    em = bl.to_mesh(bl.curve_from_polys("EmblemCurve", [shapes.star(5, 0.6, 0.25)], extrude=0.08, bevel=0.03),
                    "Emblem")
    em.location = (0, 0, 1.7)
    em.rotation_euler = (math.radians(90), 0, 0)
    bl.assign(em, bl.gold())
    bl.area_light("Key", 700, (-3, -4, 5), (0, 0, 1.6), size=2.5)
    bl.area_light("Strip", 500, (3.5, -1, 3), (0, 0, 1.7), size=0.4, size_y=4)
    bl.area_light("Back", 400, (0, 5, 4), (0, 0, 1.7), size=3)
    variant = a.opts.get("variant", "good")
    if variant == "fast":
        # UNSUCCESSFUL example kept on purpose: 100 deg in 3 s at 50 mm peaks
        # near 60 deg/s; the background crosses the frame in ~0.6 s -> judder.
        cam = bl.add_camera("Camera", lens=50)
        frames = range(1, 73)
        bpy_end = 72
        R.orbit(cam, (0, 0, 1.6), 6.0, -140, -40, frames, height=(-0.1, 0.7), timing="min_jerk", radius_end=5.4)
    else:
        # 28 deg in 5 s at 32 mm with a cruise profile: peak ~8 deg/s, so the
        # background crosses one frame width in > 7 s (RED rule of thumb).
        cam = bl.add_camera("Camera", lens=32)
        frames = range(1, 121)
        bpy_end = 120
        R.orbit(cam, (0, 0, 1.55), 5.2, -112, -84, frames, height=(0.0, 0.55), timing="cruise", radius_end=4.7)
    import bpy
    bpy.context.scene.frame_end = bpy_end
    return {"name": f"orbit_{variant}", "track": ["Camera", "Emblem"], "frames": frames,
            "qc": ["camera_qc.py {out}/track.json --out {out}/qc_camera --ease-ends --subject Emblem"]}


demo.main(build)
