"""Demo: smooth lateral dolly / tracking move with foreground parallax.

Principle: a lateral move only reads as 3D when there are objects at several
depths (foreground pillars, mid-ground hero, background wall). The camera keeps
a constant operator speed (cruise profile with min-jerk ramps) along an
arc-length path, and the aim holds the hero.

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_dolly_track.py -- --out OUT [--render 1]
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


def stage_set():
    bl.world(horizon=(0.09, 0.08, 0.10), zenith=(0.015, 0.018, 0.03), strength=1.0)
    g = bl.plane("Ground", 120)
    bl.assign(g, bl.checker_material(scale=60))
    clay = bl.clay("Pillar", 0.42)
    for row_y in (-3.2, 3.2):
        for i in range(-6, 7):
            p = bl.cylinder(f"Pillar_{row_y:+.0f}_{i:+d}", 0.28, 4.2, (i * 2.6, row_y, 2.1))
            bl.assign(p, clay)
    wall = bl.box("BackWall", (40, 0.4, 7), (0, 9, 3.5))
    bl.assign(wall, bl.clay("Wall", 0.25))
    plinth = bl.box("Plinth", (1.2, 1.2, 1.0), (0, 0, 0.5))
    bl.assign(plinth, bl.clay("Stone", 0.5))
    em = bl.to_mesh(bl.curve_from_polys("EmblemCurve", [shapes.star(5, 0.55, 0.23)], extrude=0.06, bevel=0.025),
                    "Emblem")
    em.location = (0, 0, 1.65)
    em.rotation_euler = (math.radians(90), 0, 0)
    bl.assign(em, bl.gold())
    bl.area_light("Key", 900, (-4, -5, 6), (0, 0, 1.4), size=3)
    bl.area_light("Rim", 600, (3, 4, 4), (0, 0, 1.6), size=1.0, size_y=4)
    return em


def build(a):
    variant = a.opts.get("variant", "good")
    n = 72 if variant == "fast" else 120
    bl.reset(fps=24, frame_start=1, frame_end=n)
    stage_set()
    frames = range(1, n + 1)
    if variant == "fast":
        # UNSUCCESSFUL example kept on purpose: a 15 m truck in 3 s while
        # the aim stays locked on the hero = a whip pan past the background.
        cam = bl.add_camera("Camera", lens=35)
        R.dolly_track(cam, [(-8.5, -7.6, 1.55), (-2.0, -8.3, 1.62), (6.5, -7.4, 1.75)], frames,
                      aim_point=(0, 0, 1.55), timing="cruise", ramp=(0.3, 0.3))
    else:
        # Partial pan: the aim slides 5.8 m along with the camera, so the hero
        # drifts across the frame and the PARALLAX of the pillars carries the
        # depth instead of a fast rotation. Unevenly spaced control points:
        # arc-length parametrisation keeps the operator speed constant anyway.
        cam = bl.add_camera("Camera", lens=32)
        R.dolly_track(cam, [(-5.2, -8.4, 1.55), (-1.0, -8.9, 1.62), (4.6, -8.3, 1.72)], frames,
                      aim_path=[(-3.0, 0, 1.5), (2.8, 0, 1.55)], timing="cruise", ramp=(0.3, 0.3))
    return {"name": f"dolly_track_{variant}", "track": ["Camera", "Emblem"], "frames": frames,
            "qc": ["camera_qc.py {out}/track.json --out {out}/qc_camera --ease-ends --subject Emblem"]}


demo.main(build)
