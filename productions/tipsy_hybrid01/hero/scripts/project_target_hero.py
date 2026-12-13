"""Project the authoritative C2 outlines (word_3d.json, as placed by the scene: polygon (x, y) -> world (x, d, y))
through the scene camera at its first frame (hero stills) (rasterised by raster_target.py): the exact target silhouette for the lock-up.
    blender36 -b hero/scenes/hero_C_v3.blend --python hero/scripts/project_target_hero.py -- OUT.json DEPTH_M
"""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve()
ROOT = next(p for p in HERE.parents if (p / "lib" / "starframe").is_dir())
sys.path.insert(0, str(ROOT / "productions" / "tipsy_pilot001" / "scripts"))
sys.path.insert(0, str(ROOT / "lib"))
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
import proof01_scene as P1
import json
out, depth = sys.argv[-2], float(sys.argv[-1]); lens = None
sc = bpy.context.scene
sc.frame_set(sc.frame_start)
cam = sc.camera
lens = cam.data.lens
W, H = sc.render.resolution_x, sc.render.resolution_y
data = P1.load_letters(str(ROOT / "productions/tipsy_proof02/brand/candidates/C2_PRESTIGE_WIDE_REFINED/word_3d.json"), 20.0)
polys = []
for g in data["glyphs"]:
    for k, poly in enumerate(g["polys"]):
        pts = []
        for x, y in poly:
            c = world_to_camera_view(sc, cam, Vector((x, depth, y)))
            pts.append((c.x * W, (1 - c.y) * H))
        polys.append({"hole": k > 0, "pts": pts})
json.dump({"size": [W, H], "lens": lens, "depth": depth, "polys": polys}, open(out, "w"))
print("TARGET", out, lens, depth)
