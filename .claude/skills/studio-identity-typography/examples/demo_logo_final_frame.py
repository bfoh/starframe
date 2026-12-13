"""Demo: 2D logo -> 3D glyphs -> final frame that matches the 2D logo exactly.

Input: a traced logo JSON (logo_reconstruct.py). Builds bevelled gold
glyphs, then renders the final lock-up silhouette (alpha) with four cameras:
orthographic and a sweep of focal lengths (opt lenses=, default
ortho,300,200,135,85,50), each framed so the logo's front plane maps onto the
reference. silhouette_compare.py then measures how far each lens departs
from the approved silhouette: in perspective the extrusion's back edges
project toward the frame centre, so wider lenses add pixels on the
centre-facing side of off-axis glyphs. The pipeline picks the SHORTEST lens
that still passes (most depth, still exact). Also renders one gold beauty
frame at opt cam= (default 135).
opt align=rays applies logo_to_3d.ray_align for the lens opt align_lens= (the
lock-up lens): then that lens reproduces the logo exactly, and the table
shows what happens if the camera is changed without re-aligning.

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_logo_final_frame.py -- --out OUT --opt logo=LOGO.json [--render 1]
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
sys.path.insert(0, str(_HERE.parents[2] / "cinematic-lighting-vfx" / "scripts"))

import bpy  # noqa: E402

import lighting_rigs as LR  # noqa: E402
import logo_to_3d as L3  # noqa: E402
from starframe import bl, demo  # noqa: E402

DEFAULT_LENSES = "ortho,300,200,135,85,50"


def cams(spec):
    out = []
    for t in spec.split(","):
        t = t.strip()
        out.append(("ortho", None) if t == "ortho" else ("persp", float(t)))
    return out


def build(a):
    data = L3.load(a.opts["logo"])
    bl.reset(fps=24, frame_start=1, frame_end=1)
    bl.world(color=(0.004, 0.004, 0.006))
    gold = bl.gold("Gold", roughness=0.22)
    glyphs = L3.build(data, mat=gold)
    align = a.opts.get("align", "none")          # none | rays
    if align == "rays":
        L3.ray_align(glyphs, data, lens=float(a.opts.get("align_lens", a.opts.get("cam", 135))))
    LR.metal_studio((0, 0, 1.0), scale=1.4)
    cam = bl.add_camera("Camera")
    names = [g.name for g in glyphs]
    chosen = float(a.opts.get("cam", 135))

    def after_stage(args):
        # resolution must follow the logo's aspect, after the stage preset
        L3.frame_final(cam, data, "persp", chosen)

    def post(args):
        for mode, lens in cams(args.opts.get("lenses", DEFAULT_LENSES)):
            L3.frame_final(cam, data, mode, lens or 0)
            tag = "ortho" if mode == "ortho" else f"{int(lens)}mm"
            LR.render_mask(names, os.path.join(args.out, f"final_mask_{tag}.png"))
        L3.frame_final(cam, data, "persp", chosen)
    return {"name": "logo_final_frame", "track": [], "frames": [1], "after_stage": after_stage,
            "post_render": post}


demo.main(build)
