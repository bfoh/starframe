"""Demo: procedural architectural woodwork (a craftsman's corner).

Plank wall + frame-and-panel door + rafters with a ridge beam, every board
bevelled, grain-aligned and slightly irregular. A slow push-in (2 s, cruise)
in warm low light, the kind of set HOME MADE's hut needs.

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_woodwork.py -- --out OUT [--render 1 --stage motion]
"""
import pathlib
import sys

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(_HERE.parent.parent / "scripts"))
sys.path.insert(0, str(_HERE.parents[2] / "cinematography" / "scripts"))

import woodwork as W  # noqa: E402
import camera_rigs as R  # noqa: E402
from starframe import bl, demo  # noqa: E402


def build(a):
    bl.reset(fps=24, frame_start=1, frame_end=48)
    bl.world(color=(0.01, 0.012, 0.02), strength=1.0)
    wood = W.wood_material("Wood")
    dark = W.wood_material("WoodDark", base=(0.17, 0.09, 0.045), dark=(0.06, 0.03, 0.015))
    W.plank_wall("WallL", width=1.6, height=2.4, origin=(-2.4, 0.6, 0), mat=wood, seed=11)
    W.frame_and_panel("Door", width=0.95, height=2.05, origin=(-0.8, 0.6, 0), mat=dark)
    W.plank_wall("WallR", width=1.6, height=2.4, origin=(0.15, 0.6, 0), mat=wood, seed=12)
    W.rafters("Roof", span=4.4, rise=1.3, count=5, spacing=0.55, origin=(-0.4, -0.6, 2.4), mat=dark)
    floor = bl.plane("Floor", 12)
    bl.assign(floor, bl.principled("Earth", base=(0.09, 0.06, 0.04), roughness=0.95))
    bl.area_light("WarmKey", 260, (-2.5, -2.2, 2.0), (-0.3, 0.6, 1.2), size=1.2, color=(1.0, 0.72, 0.45))
    bl.area_light("Bounce", 60, (1.8, -2.0, 0.6), (0, 0.6, 1.0), size=2.0, color=(1.0, 0.85, 0.7))
    bl.area_light("SkyFill", 40, (0, -3, 4), (0, 0.6, 1.5), size=4, color=(0.6, 0.7, 1.0))
    cam = bl.add_camera("Camera", lens=30)
    frames = range(1, 49)
    R.dolly_track(cam, [(-0.1, -4.6, 1.5), (-0.25, -3.8, 1.45)], frames, aim_point=(-0.35, 0.6, 1.35),
                  timing="cruise", ramp=(0.35, 0.35))
    return {"name": "woodwork", "track": ["Camera"], "frames": frames}


demo.main(build)
