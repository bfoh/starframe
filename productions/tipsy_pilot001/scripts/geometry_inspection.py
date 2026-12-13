"""PROOF_01_V2 letter geometry inspection: the SAME T I P S Y meshes the proof flies through.

    blender36 -b --factory-startup --python-exit-code 1 --python geometry_inspection.py -- OUT_DIR [--res 960x540]

Builds the letters with proof01_scene.build_letters (tipsy_clean.json trace, cap height 20 m, depth 0.4 H,
bevel 0.012 H, resting positions, nothing animated) and renders, Cycles CPU at the motion stage:
  v1_front   orthographic, looking +y at the front faces (clay)
  v2_high_oblique  perspective 35 mm from the front-left, 35 deg above
  v3_side    orthographic from the left (-x): extrusion depth and common height
  v4_top     orthographic from above: kerning, depth, the T-I room the camera uses
  v5_back    orthographic from behind (+y): the designed back (reads mirrored, by construction)
  v6_wire    wireframe over clay, perspective from the front-left
  sil_front  orthographic front, letters only, film transparent (alpha = silhouette) for silhouette_compare
Writes OUT_DIR/views/*.png, OUT_DIR/views.json (cameras), OUT_DIR/geometry.blend and runs mesh_integrity
on every letter (OUT_DIR/mesh_integrity.json).
"""
import json
import math
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = pathlib.Path(argv[0])
RES = (960, 540)
ONLY_SIL = "--only-sil" in argv
ONLY = argv[argv.index("--only") + 1].split(",") if "--only" in argv else None
if "--res" in argv:
    RES = tuple(int(v) for v in argv[argv.index("--res") + 1].split("x"))

import bpy  # noqa: E402
import mathutils  # noqa: E402
import proof01_scene as P  # noqa: E402
from starframe import bl  # noqa: E402

sys.path.insert(0, str(P.ROOT / ".claude" / "skills" / "3d-modeling-materials" / "scripts"))
import mesh_integrity as MI  # noqa: E402

H = 20.0
bl.reset(fps=24, frame_start=1, frame_end=1)
data = P.load_letters(str(P.PROD / "brand" / "tipsy_clean.json"), H)
letters = P.build_letters(data, H, 0.40, 0.012, None)
clay = bl.clay("InspectClay", value=0.62, roughness=0.6)
for o in letters:
    bl.assign(o, clay)
floor = bl.plane("Floor", size=60 * H, location=(0, 0, 0))
bl.assign(floor, bl.clay("InspectFloor", value=0.14, roughness=0.8))
bl.world(horizon=(0.05, 0.055, 0.07), zenith=(0.11, 0.12, 0.15), strength=1.0)
P._sun("SunKey", 2.0, -15.0, 50.0, (1.0, 1.0, 1.0), angle=2.0)

# wireframe duplicates (hidden except in v6)
wire_mat = bl.emission("Wire", (0.02, 0.03, 0.06), 1.0)
wires = []
for o in letters:
    w = o.copy()
    w.data = o.data.copy()
    w.name = o.name + "_wire"
    bpy.context.scene.collection.objects.link(w)
    m = w.modifiers.new("wf", "WIREFRAME")
    m.thickness = 0.06
    m.use_replace = True
    # first render: even/relative offset threw long spikes across the floor from sharp corners of the
    # curved letters (a modifier artefact; mesh_integrity on the letters is clean)
    m.use_even_offset = False
    m.use_relative_offset = False
    w.data.materials.clear()
    w.data.materials.append(wire_mat)
    w.hide_render = True
    wires.append(w)

W = 4.27 * H
VIEWS = [
    ("v1_front", "ORTHO", (0.0, -300.0, 0.5 * H), (0.0, 0.0, 0.5 * H), 1.12 * W, None),
    ("v2_high_oblique", "PERSP", (-1.25 * W, -2.6 * W, 1.9 * W), (0.0, 0.2 * H, 0.3 * H), 35.0, None),
    ("v3_side", "ORTHO", (-300.0, 0.2 * H, 0.5 * H), (0.0, 0.2 * H, 0.5 * H), 2.1 * H, None),
    ("v4_top", "ORTHO", (0.0, 0.2 * H, 300.0), (0.0, 0.2 * H, 0.0), 1.12 * W, None),
    ("v5_back", "ORTHO", (0.0, 300.0, 0.5 * H), (0.0, 0.0, 0.5 * H), 1.12 * W, None),
    ("v6_wire", "PERSP", (-0.9 * W, -1.7 * W, 0.55 * W), (0.0, 0.2 * H, 0.45 * H), 35.0, "wire"),
]
sc = bpy.context.scene
settings = bl.set_stage("motion", res=RES, samples=32)
sc.render.use_motion_blur = False
cams = {}
for name, kind, loc, tgt, lens_or_scale, flag in VIEWS:
    cd = bpy.data.cameras.new(name)
    cd.sensor_width = P.SENSOR
    cd.clip_end = 2000.0
    if kind == "ORTHO":
        cd.type = "ORTHO"
        cd.ortho_scale = lens_or_scale
    else:
        cd.lens = lens_or_scale
    co = bpy.data.objects.new(name, cd)
    sc.collection.objects.link(co)
    co.location = loc
    if name == "v4_top":  # straight down: aim() is degenerate (view axis parallel to world up)
        co.rotation_euler = (0.0, 0.0, 0.0)
    else:
        co.rotation_mode = "QUATERNION"
        co.rotation_quaternion = P.aim(loc, tgt)
    cams[name] = dict(kind=kind, loc=loc, target=tgt, lens_or_ortho_scale=lens_or_scale)
    sc.camera = co
    if ONLY_SIL or (ONLY and name not in ONLY):
        continue
    for w in wires:
        w.hide_render = flag != "wire"
    if flag == "wire":
        for o in letters:
            o.hide_render = False
    bl.render_frames(str(OUT / "views" / name), [1], settings=settings)

if ONLY:
    print("SF_GEOM_OK", OUT, "(only", ONLY, ")")
    sys.exit(0)
# silhouette: letters only, transparent film
for w in wires:
    w.hide_render = True
floor.hide_render = True
sc.render.film_transparent = True
sc.render.image_settings.color_mode = "RGBA"  # (first run wrote RGB: no alpha, silhouette_compare misread it)
sc.camera = bpy.data.objects["v1_front"]
bl.render_frames(str(OUT / "views" / "sil_front"), [1], settings=settings)
sc.render.film_transparent = False
sc.render.image_settings.color_mode = "RGB"
floor.hide_render = False
if ONLY_SIL:
    print("SF_GEOM_OK", OUT, "(silhouette only)")
    sys.exit(0)

res = {}
for o in letters:
    try:
        res[o.name] = MI.check(o)
    except Exception as e:  # report, do not hide
        res[o.name] = {"error": repr(e)}
json.dump(res, open(OUT / "mesh_integrity.json", "w"), indent=1, default=str)
json.dump({"cameras": cams, "cap_height_m": H, "depth_m": 0.4 * H, "bevel_m": 0.012 * H,
           "logo": str(P.PROD / "brand" / "tipsy_clean.json"), "settings": settings},
          open(OUT / "views.json", "w"), indent=1, default=str)
bl.save(str(OUT / "geometry.blend"))
print("SF_GEOM_OK", OUT)
