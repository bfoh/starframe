"""Demo: atmospheric cloud progression during an ascent.

A real volumetric cloud deck (lighting_rigs.cloud_slab) instead of flat cards
(the STARBOY sky used ten transparent planes). The crane ascent
(camera_rigs.crane_ascent) rises from 30 m to 175 m THROUGH the deck (95-145 m):
underside -> inside -> broken tops, which is what makes height readable.
Coverage grows 0.48 -> 0.60 and the noise evolves, so the clouds form and
drift rather than sitting as a static texture. Sun low and warm.

Cost note: volumes are the slowest thing Cycles does on this CPU. Blocking
uses volume_step_rate 4 and 320x180; measure s/frame before any longer run.

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_cloud_progression.py -- --out OUT --render 1 --stage blocking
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
sys.path.insert(0, str(_HERE.parents[2] / "cinematography" / "scripts"))

import bpy  # noqa: E402

import camera_rigs as R  # noqa: E402
import lighting_rigs as LR  # noqa: E402
from starframe import bl, demo  # noqa: E402
from starframe import easing as E  # noqa: E402

END = 48
EDGE = 0.08


def build(a):
    bl.reset(fps=24, frame_start=1, frame_end=END)
    bl.world(horizon=(0.52, 0.47, 0.42), zenith=(0.06, 0.15, 0.42), strength=1.0)
    g = bl.plane("Ground", 6000)
    bl.assign(g, bl.checker_material("Fields", c1=(0.15, 0.2, 0.09), c2=(0.11, 0.16, 0.07), scale=900))
    # deck z 95..145 between the camera's start (30 m) and end (175 m): the
    # ascent passes THROUGH it (underside -> inside -> tops), which is what
    # makes the rise readable; v1 kept the deck far off and read as a backdrop.
    deck, noise, cov = LR.cloud_slab(center=(0, 600, 120), size=(4000, 2600, 50), density=0.14, coverage=0.48,
                                     scale=0.0025, edge=EDGE)
    sun = bpy.data.lights.new("Sun", "SUN")
    sun.energy = 4.0
    sun.color = (1.0, 0.85, 0.68)
    sun.angle = math.radians(1.0)
    so = bl.link(bpy.data.objects.new("Sun", sun))
    so.rotation_euler = (math.radians(76), 0, math.radians(195))  # sun ~14 deg up, behind-left: warm rims
    frames = range(1, END + 1)
    for f in frames:  # coverage grows (clouds form) + noise evolves, min-jerk timed
        u = E.min_jerk((f - 1) / (END - 1))
        cov.inputs["From Min"].default_value = 1.0 - (0.48 + 0.12 * u)
        cov.inputs["From Max"].default_value = 1.0 - (0.48 + 0.12 * u) + EDGE
        noise.inputs["W"].default_value = 0.6 * (f - 1) / 24
        cov.inputs["From Min"].keyframe_insert("default_value", frame=f)
        cov.inputs["From Max"].keyframe_insert("default_value", frame=f)
        noise.inputs["W"].keyframe_insert("default_value", frame=f)
    cam = bl.add_camera("Camera", lens=28, clip_end=30000)
    R.crane_ascent(cam, frames, start=(0, -60, 30), end=(0, 160, 175), pitch_deg=(7.0, -7.0),
                   rise=("min_jerk", 0.0, 1.0), tilt=("min_jerk", 0.25, 0.9))

    def after_stage(args):
        bpy.context.view_layer.material_override = None  # volumes need their own material
        sc = bpy.context.scene
        sc.cycles.volume_bounces = max(1, sc.cycles.volume_bounces)
    return {"name": "cloud_progression", "track": ["Camera"], "frames": frames, "after_stage": after_stage}


demo.main(build)
