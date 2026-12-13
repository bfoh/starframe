"""Type silhouette at 2x pixel density (Blender 3.6), to tell a pixel-filter limit from a geometry error.

    nice -n 19 blender36 -b identity/micaf_identity.blend --python-exit-code 1 --python scripts/id_typezoom.py -- --out identity

Same camera POSITION as the lock-up (so ray_align stays exact: lens shift does not move the centre of projection),
lens x2 and a shift that centres the type block. Writes masks/type_zoom2.png and type_zoom2_box.json (the
trace_ref --box for this view, in 1920x1080 composition px).
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import bpy  # noqa: E402

import micaf_scene as MS  # noqa: E402
from starframe import bl  # noqa: E402

Z = float(bl.args_after_dashes()[bl.args_after_dashes().index("--zoom") + 1]) if "--zoom" in bl.args_after_dashes() else 2.0
a = bl.args_after_dashes()
out = pathlib.Path(a[a.index("--out") + 1]).resolve()
sc = bpy.context.scene
cam = bpy.data.objects["CamLock"]
sc.camera = cam
# type block centre in composition px at the lock-up lens
pts = [MS.comp_px(p) for gi, _ in MS.MICAF_G + MS.STUDIOS_G for poly in MS.DATA["glyphs"][gi]["polys"] for p in poly]
tcx = (min(p[0] for p in pts) + max(p[0] for p in pts)) / 2
tcy = (min(p[1] for p in pts) + max(p[1] for p in pts)) / 2
fw, fh = MS.COMP
sx, sy = Z * (tcx - fw / 2) / fw, -Z * (tcy - fh / 2) / fw
cam.data.lens = MS.LENS * Z
cam.data.shift_x, cam.data.shift_y = sx, sy
x0, y0, bw, bh = MS.ref_box()
box = (fw / 2 + Z * (x0 - fw / 2) - sx * fw, fh / 2 + Z * (y0 - fh / 2) + sy * fw, Z * bw, Z * bh)
bl.set_stage("lookdev", res=(1600, 900), samples=16)
MS.standard_view(sc)
sc.render.film_transparent = True
sc.render.image_settings.color_mode = "RGBA"
sc.cycles.use_denoising = False
bpy.context.view_layer.material_override = MS.emit_material("MaskWhite2", "#FFFFFF", 1.0)
for o in bpy.data.objects:
    if o.type == "MESH":
        o.hide_render = not o.name.startswith("T_")
bl.guard_resolution(sc)
sc.render.filepath = str(out / "masks" / f"type_zoom{Z:g}.png")
bpy.ops.render.render(write_still=True)
(out / "masks" / f"type_zoom{Z:g}_box.json").write_text(json.dumps({"zoom": Z, "shift": [sx, sy], "box": box}))
print("SF_BOX", ",".join(f"{v:.4f}" for v in box))
