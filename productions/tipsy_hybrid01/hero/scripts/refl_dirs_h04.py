"""Where do the visible dark sidewalls reflect FROM? (H04 lighting study L2 design aid, MEASURED.)

    blender36 -b --factory-startup --python-exit-code 1 --python refl_dirs_h04.py -- --comp B|C --out DIR [--res 320x180]

Every sidewall / top / back face emits its mirror direction R = 2(N.I)N - I (the direction a light or a reflection card
must sit in to appear in that pixel), encoded as colour (R + 1) / 2; fronts, bevels, floor and sky are black.
Raw view, 1 sample, box filter. refl_map.py turns the frame into a direction histogram.
Same letters (C2 master) and the same H03 v3 cameras as world_v3.py.
"""
import argparse
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
import world_v3 as W  # noqa: E402
import hero_scene as HS  # noqa: E402
from hero_scene import H  # noqa: E402

import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402
from starframe import bl  # noqa: E402

CAMS = {"B": {"cam": "44,-4.5,0.5", "tgt": "-40,16,13"}, "C": {"cam_z": "5"}}


def refl_material():
    m = bpy.data.materials.new("ReflDir")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    dot = nt.nodes.new("ShaderNodeVectorMath")
    dot.operation = "DOT_PRODUCT"
    sc = nt.nodes.new("ShaderNodeVectorMath")
    sc.operation = "SCALE"
    sub = nt.nodes.new("ShaderNodeVectorMath")
    sub.operation = "SUBTRACT"
    mul2 = nt.nodes.new("ShaderNodeMath")
    mul2.operation = "MULTIPLY"
    mul2.inputs[1].default_value = 2.0
    half = nt.nodes.new("ShaderNodeVectorMath")
    half.operation = "MULTIPLY_ADD"
    half.inputs[1].default_value = (0.5, 0.5, 0.5)
    half.inputs[2].default_value = (0.5, 0.5, 0.5)
    em = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(geo.outputs["Normal"], dot.inputs[0])
    nt.links.new(geo.outputs["Incoming"], dot.inputs[1])
    nt.links.new(dot.outputs["Value"], mul2.inputs[0])
    nt.links.new(geo.outputs["Normal"], sc.inputs[0])
    nt.links.new(mul2.outputs[0], sc.inputs["Scale"])
    nt.links.new(sc.outputs[0], sub.inputs[0])
    nt.links.new(geo.outputs["Incoming"], sub.inputs[1])
    nt.links.new(sub.outputs[0], half.inputs[0])
    nt.links.new(half.outputs[0], em.inputs["Color"])
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    return m


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    ap = argparse.ArgumentParser()
    ap.add_argument("--comp", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--res", default="320x180")
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    sc = bl.reset(fps=24, frame_start=1, frame_end=1)
    data, _ = W.load_word({})
    letters = HS.P2.build_letters(data, H, 0.5, 0.03, mode="plan")
    bpy.context.view_layer.update()
    xs = [(L.matrix_world @ Vector(c)).x for L in letters for c in L.bound_box]
    word = {"x0": min(xs), "x1": max(xs)}
    black = bl.emission("Black", (0, 0, 0), 0.0)
    rm = refl_material()
    HS.assign_letters(letters, (black, rm, rm, black))       # (front, side, back, bevel)
    floor = bl.plane("Floor", size=8000)
    bl.assign(floor, black)
    bl.world(color=(0, 0, 0), strength=0.0)
    o = CAMS[a.comp]
    cam, _ = W.cam_C(o, word) if a.comp == "C" else W.cam_look(o, (0, -80, 5), (0, 0, 10))
    sc.camera = cam
    bl.set_stage("blocking", sc, res=tuple(int(v) for v in a.res.split("x")))
    bpy.context.view_layer.material_override = None
    c = sc.cycles
    c.samples, c.use_adaptive_sampling, c.use_denoising = 1, False, False
    c.pixel_filter_type, c.filter_width, c.max_bounces = "BOX", 1.0, 0
    sc.view_settings.view_transform, sc.view_settings.look = "Raw", "None"
    sc.render.use_motion_blur = False
    sc.render.image_settings.color_depth = "16"
    bl.render_frames(a.out, frames=[1], scene=sc, prefix=a.comp + "_")


if __name__ == "__main__":
    main()
