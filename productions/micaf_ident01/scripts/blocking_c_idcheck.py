"""Identity masks of the Direction C lock-up (frame 300 of stages/blocking/C_v01/blocking_c.blend).

    nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python scripts/blocking_c_idcheck.py -- \
        --blend stages/blocking/C_v01/blocking_c.blend --out stages/blocking/C_v01/qc/identity [--frame 300]

Also used for Direction B (4 Dec 2026): `--prefix b` names the masks b_lock_*.png; the back card is removed only if
the scene has one, and every other object without a brand or type material (B's sheets and band window) is hidden.

Writes RGBA masks at 1600x667 (2.40:1, below the 1920/1080 gate): white emission override, film transparent, the back
card removed, so alpha is pure geometry as seen by the lock-up camera:
  c_lock_mark.png   the three pieces only
  c_lock_full.png   the pieces + MICAF STUDIOS
The C pieces are the storyboard's straight extrusions (thick 4 = 0.24 m), not v14's ray-aligned walls, so any wall
seen inside the cuts shows up here as extra silhouette.
"""
import pathlib
import sys

import bpy

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "lib"))
from starframe import bl  # noqa: E402

a = bl.args_after_dashes()
blend = pathlib.Path(a[a.index("--blend") + 1]).resolve()
out = pathlib.Path(a[a.index("--out") + 1]).resolve()
frame = int(a[a.index("--frame") + 1]) if "--frame" in a else 300
prefix = a[a.index("--prefix") + 1] if "--prefix" in a else "c"
out.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=str(blend))
sc = bpy.context.scene
sc.frame_set(frame)
for o in [o for o in bpy.data.objects if o.active_material and o.active_material.name == "BackCard"]:
    bpy.data.objects.remove(o)
keep = ("M_Brand", "M_MICAF", "M_STUDIOS")
for o in bpy.data.objects:   # anything else that renders at this frame and is not the mark or the type
    if o.type == "MESH" and not o.name.startswith("Type") and not (
            o.active_material and o.active_material.name.startswith(keep)) and not o.hide_render:
        print("SF_HIDE", o.name, o.active_material.name if o.active_material else None, flush=True)
        o.animation_data_clear()
        o.hide_render = True
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1600, 667, 100
sc.render.film_transparent = True
sc.render.image_settings.color_mode = "RGBA"
sc.cycles.samples = 16
sc.use_nodes = False                       # no glow in a geometry mask
white = bl.emission("SF_MaskWhite", (1, 1, 1), 1.0)
bpy.context.view_layer.material_override = white
types = [o for o in bpy.data.objects if o.name.startswith("Type")]
for o in types:
    o.animation_data_clear()
for name, show_type in ((f"{prefix}_lock_mark", False), (f"{prefix}_lock_full", True)):
    for o in types:
        o.hide_render = not show_type
    bl.guard_resolution(sc)
    sc.render.filepath = str(out / f"{name}.png")
    bpy.ops.render.render(write_still=True)
    print("SF_MASK", name, flush=True)
