"""Demo: volumetric projector beam in a dark room.

The scattering medium exists only inside a cone that contains the spot
light's cone (lighting_rigs.projector_beam). Dust drifts by animating the
noise W coordinate (slow: 0.25 units/s). The screen catches the image area.
The camera sits off-axis so the beam is seen side-on (a beam seen end-on has
no length and reads as a glow).

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_projector_beam.py -- --out OUT --render 1 --stage blocking
QC:   python3 ../scripts/light_qc.py OUT/frames/f0001.png --mask OUT/mask_screen.png --beam-mask OUT/mask_beam.png --out OUT/qc_light --profile beam
"""
import os
import pathlib
import sys

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(_HERE.parent.parent / "scripts"))

import bpy  # noqa: E402

import lighting_rigs as LR  # noqa: E402
from starframe import bl, demo  # noqa: E402

END = 24


def build(a):
    bl.reset(fps=24, frame_start=1, frame_end=END)
    bl.world(color=(0.002, 0.002, 0.003))
    dark = bl.principled("Wall", base=(0.05, 0.045, 0.04), roughness=0.9)
    for name, size, loc in (("Floor", (8, 10, 0.1), (0, 0, -0.05)), ("BackWall", (8, 0.1, 4), (0, 4, 2)),
                            ("LeftWall", (0.1, 10, 4), (-4, 0, 2)), ("Ceiling", (8, 10, 0.1), (0, 0, 4.05))):
        bl.assign(bl.box(name, size, loc), dark)
    screen = bl.box("Screen", (3.2, 0.05, 1.8), (0.6, 3.9, 2.0))
    bl.assign(screen, bl.principled("ScreenMat", base=(0.85, 0.85, 0.82), roughness=0.95))
    proj = bl.box("Projector", (0.35, 0.5, 0.25), (-2.6, -3.0, 2.6))
    bl.assign(proj, bl.principled("ProjBody", base=(0.08, 0.08, 0.09), metallic=0.6, roughness=0.4))
    spot, cone, noise = LR.projector_beam((-2.45, -2.7, 2.6), (0.6, 3.9, 2.0), angle_deg=16, energy=2600,
                                          density=0.16, dust=0.7)   # 0.09 gave contrast 0.087 < 0.10
    for f, w in ((1, 0.0), (END, 0.25 * END / 24)):
        noise.inputs["W"].default_value = w
        noise.inputs["W"].keyframe_insert("default_value", frame=f)
    act = bpy.data.materials["BeamDust"].node_tree.animation_data.action
    for fc in act.fcurves:
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"
    bl.area_light("Practical", 8, (2.5, -2, 3.5), (0, 0, 1), size=1.0, color=(0.7, 0.8, 1.0))
    bl.add_camera("Camera", lens=24, location=(3.3, -3.6, 1.55), target=(-0.6, 0.6, 2.1))

    def post(args):
        LR.render_mask(["Screen"], os.path.join(args.out, "mask_screen.png"))
        LR.render_mask(["BeamVolume"], os.path.join(args.out, "mask_beam.png"))
    return {"name": "projector_beam", "track": ["Camera"], "frames": range(1, END + 1), "post_render": post}


demo.main(build)
