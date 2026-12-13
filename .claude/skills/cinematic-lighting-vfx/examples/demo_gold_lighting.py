"""Demo: metallic gold lighting, good vs bad, measured.

The same bevelled gold emblem lit two ways:
  studio (default)  softbox + two strip lights + top, dark surround
  point             three small point lights (the common failure)
Renders one still each (lookdev) plus an alpha mask, then
light_qc.py --gold measures clipping, highlight share, form range,
separation and gold hue/saturation.

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_gold_lighting.py -- --out OUT --render 1 --stage lookdev [--opt variant=point]
QC:   python3 ../scripts/light_qc.py OUT/frames/f0001.png --mask OUT/mask.png --out OUT/qc_light --gold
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
sys.path.insert(0, str(_HERE.parents[2] / "3d-modeling-materials" / "scripts"))

import emblem_builder as EB  # noqa: E402
import lighting_rigs as LR  # noqa: E402
from starframe import bl, demo, shapes  # noqa: E402


def build(a):
    variant = a.opts.get("variant", "studio")
    bl.reset(fps=24, frame_start=1, frame_end=1)
    bl.world(color=(0.004, 0.004, 0.006))
    gold = bl.gold("Gold", roughness=0.2)
    root, parts = EB.emblem("Emblem", [shapes.star(5, 0.5, 0.21)], depth=0.06, bevel_frac=0.025,
                            tiers=((0.66, 0.03),), mat=gold)
    root.location = (0, 0, 1.2)
    root.rotation_euler = (math.radians(90), 0, math.radians(-14))
    floor = bl.plane("Floor", 30)
    bl.assign(floor, bl.principled("FloorMat", base=(0.02, 0.02, 0.025), roughness=0.35))
    if variant == "point":
        LR.point_lights((0, 0, 1.2))
    else:
        LR.metal_studio((0, 0, 1.2))
    bl.add_camera("Camera", lens=70, location=(0, -4.2, 1.3), target=(0, 0, 1.2))
    names = [p.name for p in parts]

    def post(args):
        LR.render_mask(names, os.path.join(args.out, "mask.png"))
    return {"name": f"gold_lighting_{variant}", "track": [], "frames": [1], "post_render": post}


demo.main(build)
