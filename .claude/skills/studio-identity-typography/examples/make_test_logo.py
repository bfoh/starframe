"""Generate a generic flat test logo (a star in a ring + a wordmark) as an RGBA
PNG, rendered orthographically. It stands in for a client's approved 2D
logo so the library's examples never copy client artwork. Built-in Blender
font (bundled, free licence).

Run:  blender36 -b --factory-startup --python-exit-code 1 --python make_test_logo.py -- --out OUT_DIR
Out:  OUT_DIR/test_logo.png (1600x900, white on transparent)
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

import bpy  # noqa: E402

from starframe import bl, shapes  # noqa: E402


def main():
    out = bl.args_after_dashes()[bl.args_after_dashes().index("--out") + 1]
    os.makedirs(out, exist_ok=True)
    bl.reset(fps=24, frame_start=1, frame_end=1)
    white = bl.emission("White", (1, 1, 1), 1.0)
    mark = bl.curve_from_polys("Mark", [shapes.star(5, 0.36, 0.15)] + [], extrude=0.0, bevel=0.0)
    ring = bl.curve_from_polys("RingMark", shapes.ring(0.52, 0.45, 160), extrude=0.0, bevel=0.0)
    for o in (mark, ring):
        o.location = (-1.55, 0.0, 0)
        bl.assign(o, white)
    cu = bpy.data.curves.new("Word", "FONT")
    cu.body = "STARFRAME"
    cu.size = 0.52
    cu.align_x = "LEFT"
    cu.align_y = "CENTER"
    cu.space_character = 1.06
    t = bl.link(bpy.data.objects.new("Word", cu))
    t.location = (-0.85, -0.02, 0)
    bl.assign(t, white)
    # content spans x -2.07 .. 2.05: centre it with a margin (v1 clipped the ring
    # at the left edge, which turned it into a C-shape with no hole)
    cam = bl.add_camera("Cam", location=(0.0, 0, 10), target=(0.0, 0, 0))
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = 4.9
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.samples = 16
    sc.cycles.device = "CPU"
    sc.render.film_transparent = True
    sc.render.resolution_x, sc.render.resolution_y = 1600, 900
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    sc.view_settings.view_transform = "Standard"
    sc.render.filepath = os.path.join(out, "test_logo.png")
    bl.guard_resolution()
    bpy.ops.render.render(write_still=True)
    print("SF_LOGO_OK", sc.render.filepath)


main()
