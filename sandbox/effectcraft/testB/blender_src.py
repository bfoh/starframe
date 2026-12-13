"""EffectCraft Test B source: a bevelled object, a camera move, beauty RGBA + mist (depth) passes.

    SF_GATES=... nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python blender_src.py -- OUT_DIR

48 frames (2 s at 24 fps), 960x540, Cycles CPU 16 samples, film transparent. Writes
OUT/beauty/f0001.png.. (RGBA, straight alpha, sRGB/Filmic), OUT/mist/mist0001.png.. (16-bit grey,
0 = near, 1 = far over 10-60 m), OUT/source.blend and OUT/source.json (camera keys, settings).
"""
import json
import math
import os
import pathlib
import sys

import bpy
import mathutils

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "lib" / "starframe").is_dir())
sys.path.insert(0, str(ROOT / "lib"))
from starframe import bl  # noqa: E402

OUT = pathlib.Path(sys.argv[sys.argv.index("--") + 1])
bl.reset(fps=24, frame_start=1, frame_end=48)
sc = bpy.context.scene
bpy.ops.mesh.primitive_cube_add(size=4.0, location=(0, 0, 2.0))
ob = bpy.context.active_object
ob.name = "BevelBlock"
ob.scale = (2.0, 0.6, 1.0)
bpy.ops.object.transform_apply(scale=True)
bv = ob.modifiers.new("bevel", "BEVEL")
bv.width = 0.18
bv.segments = 4
m = bl.principled("WarmWhite", base=(0.8, 0.78, 0.74), metallic=0.0, roughness=0.3)
bl.assign(ob, m)
bl.world(color=(0.02, 0.025, 0.05), strength=1.0)
bl.area_light("Key", 3000.0, (-6, -8, 8), target=(0, 0, 2), size=4.0)
bl.area_light("Rim", 1500.0, (5, 6, 5), target=(0, 0, 2), size=2.0, color=(1.0, 0.7, 0.35))
cam = bl.add_camera("Camera", lens=35.0, location=(-9, -14, 4), target=(0, 0, 2))
keys = {1: (-9.0, -14.0, 4.0), 48: (6.0, -13.0, 3.0)}
# aim with a Track To constraint (v1 keyed two to_euler() results: the Z angle wrapped and the camera
# spun away from the object after ~f30)
aim_t = bpy.data.objects.new("AimTarget", None)
sc.collection.objects.link(aim_t)
aim_t.location = (0.0, 0.0, 2.0)
con = cam.constraints.new("TRACK_TO")
con.target = aim_t
con.track_axis = "TRACK_NEGATIVE_Z"
con.up_axis = "UP_Y"
for f, loc in keys.items():
    cam.location = loc
    cam.keyframe_insert("location", frame=f)
settings = bl.set_stage("motion", res=(960, 540), samples=16)
sc.render.film_transparent = True
sc.render.image_settings.color_mode = "RGBA"
sc.render.use_motion_blur = False
# mist (depth) pass through the compositor
vl = sc.view_layers[0]
vl.use_pass_mist = True
sc.world.mist_settings.start = 10.0
sc.world.mist_settings.depth = 50.0
sc.use_nodes = True
nt = sc.node_tree
for n in list(nt.nodes):
    nt.nodes.remove(n)
rl = nt.nodes.new("CompositorNodeRLayers")
comp = nt.nodes.new("CompositorNodeComposite")
nt.links.new(rl.outputs["Image"], comp.inputs["Image"])
nt.links.new(rl.outputs["Alpha"], comp.inputs["Alpha"])
fo = nt.nodes.new("CompositorNodeOutputFile")
fo.base_path = str(OUT / "mist")
fo.format.file_format = "PNG"
fo.format.color_mode = "BW"
fo.format.color_depth = "16"
fo.file_slots[0].path = "mist"
nt.links.new(rl.outputs["Mist"], fo.inputs[0])
log = bl.render_frames(str(OUT / "beauty"), list(range(1, 49)), settings=settings)
bl.save(str(OUT / "source.blend"))
json.dump({"frames": [1, 48], "fps": 24, "res": [960, 540], "camera_keys": keys, "settings": settings,
           "alpha": "PNG RGBA, straight (unassociated) alpha", "view_transform": sc.view_settings.view_transform,
           "mist": {"start": 10.0, "depth": 50.0}, "render_seconds": log.get("total_seconds")},
          open(OUT / "source.json", "w"), indent=1, default=str)
print("SF_TESTB_SRC_OK", OUT)
