"""Traced logo JSON -> bevelled 3D glyphs + final-frame camera match (Blender).

build(json_path, depth_frac, bevel_frac) -> list of glyph objects (one per
glyph group, origin at its own centre so it can be animated), upright in the
XZ plane facing -Y, with the logo's front faces on the plane y = 0.

frame_final(cam, data, mode, lens): places the camera so the FRONT plane of
the logo maps onto the reference image pixel for pixel:
  ortho        exact (no perspective): the reference IS an orthographic view
  perspective  distance d = frame_width_m * lens / sensor_width; extrusion
               sides of off-centre glyphs become visible, so the silhouette
               grows. Longer lenses converge to the orthographic match.

ray_align(objs, data, lens, ...): RAY-ALIGNED EXTRUSION. A plain extrusion
seen through a perspective lock-up camera shows its side walls on every
off-axis glyph: measured on the test logo, IoU 0.967 at 300 mm and 0.866 at
50 mm (fails 0.98). Scaling each glyph's BACK face by k = (d + depth) / d
about the camera's optical axis puts every side wall on a view ray, so the
walls vanish at the lock-up camera and the silhouette equals the 2D logo at
ANY focal length, while the letters keep their real depth for the moves
before the lock-up. Taper is tiny (k = 1.014 at 50 mm, 1.002 at 300 mm).
The lock-up camera and the geometry are then designed together: change the
lens or the camera position and ray_align must be re-run.
"""
import json
import pathlib
import sys

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(_HERE.parents[2] / "3d-modeling-materials" / "scripts"))

import bpy  # noqa: E402
import mathutils  # noqa: E402

import emblem_builder as EB  # noqa: E402
from starframe import bl  # noqa: E402


def load(path):
    with open(path) as f:
        return json.load(f)


def stroke_width(polys):
    """Mean stroke width of a glyph: 2 * area / perimeter (holes included)."""
    def area(p):
        return 0.5 * sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(p, p[1:] + p[:1]))
    A = abs(area(polys[0])) - sum(abs(area(p)) for p in polys[1:])
    P = sum(sum(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 for (x0, y0), (x1, y1) in zip(p, p[1:] + p[:1])) for p in polys)
    return 2 * A / P if P else 0.0


def build(data, depth_frac=0.035, bevel_frac=0.004, mat=None, prefix="G", z_center=1.0, stroke_frac=0.25,
          rim_only=True, clean=True):
    """Glyphs as separate solids. depth/bevel are fractions of logo height.
    Each glyph's bevel is min(bevel_frac * H, stroke_frac * its stroke width)
    so small lettering (HOME MADE "PRODUCTIONS", ~6 mm strokes on a 1 m logo)
    is not bevelled as deep as the hero letters; rim-only bevel + clean-up
    (emblem_builder.solid) keeps traced outlines free of degenerate faces."""
    H = data["height_m"]
    depth, bevel = depth_frac * H, bevel_frac * H
    up = mathutils.Euler((1.5707963267948966, 0, 0)).to_matrix().to_4x4()
    out = []
    for i, g in enumerate(data["glyphs"]):
        polys = [[tuple(p) for p in poly] for poly in g["polys"]]
        cx = sum(p[0] for p in polys[0]) / len(polys[0])
        cy = sum(p[1] for p in polys[0]) / len(polys[0])
        local = [[(x - cx, y - cy) for x, y in poly] for poly in polys]
        # back at local z=-depth, front at z=0 -> after 'up', front plane is y=0
        bw = min(bevel, stroke_frac * stroke_width(local)) if stroke_frac else bevel
        o = EB.solid(f"{prefix}{i:02d}", local, depth, bw, mat=mat, z_offset=-depth, rim_only=rim_only, clean=clean)
        o.matrix_world = mathutils.Matrix.Translation((cx, 0.0, cy + z_center)) @ up
        out.append(o)
    return out


def lockup_distance(data, mode="persp", lens=135.0, sensor=36.0):
    return 20.0 if mode == "ortho" else data["frame_width_m"] * lens / sensor


def ray_align(objs, data, lens=135.0, depth_frac=0.035, z_center=1.0, sensor=36.0):
    """Scale back-face vertices (local z < 0) so they project onto the front
    outline from the lock-up camera at (0, -d, z_center). Run BEFORE animating
    (uses each object's rest placement)."""
    d = lockup_distance(data, "persp", lens, sensor)
    for o in objs:
        M = o.matrix_world.copy()
        Mi = M.inverted()
        for v in o.data.vertices:
            if v.co.z < -1e-7:                       # behind the front plane (depth runs to local -z)
                w = M @ v.co                         # world: y = depth behind the front plane
                k = (d + w.y) / d
                w.x = w.x * k
                w.z = z_center + (w.z - z_center) * k
                v.co = Mi @ w
        o.data.update()
    return d


def final_matrices(objs):
    return {o.name: [v for row in o.matrix_world for v in row] for o in objs}


def frame_final(cam, data, mode="ortho", lens=135.0, z_center=1.0, sensor=36.0):
    """Camera that maps the logo's front plane (y=0) onto the reference frame."""
    W = data["frame_width_m"]
    c = cam.data
    c.sensor_fit = "HORIZONTAL"
    c.sensor_width = sensor
    c.shift_x = c.shift_y = 0.0
    if mode == "ortho":
        c.type = "ORTHO"
        c.ortho_scale = W
        d = 20.0
    else:
        c.type = "PERSP"
        c.lens = lens
        d = W * lens / sensor
    c.clip_start, c.clip_end = 0.01, d + 100
    cam.rotation_mode = "XYZ"
    cam.rotation_euler = (1.5707963267948966, 0, 0)
    cam.location = (0.0, -d, z_center)
    sc = bpy.context.scene
    iw, ih = data["image_size"]
    k = 800 / iw
    sc.render.resolution_x, sc.render.resolution_y = int(round(iw * k)), int(round(ih * k))
    return d


def brand_frame_data(data, frame_px=(1920, 1080), logo_box_px=None):
    """The logo image placed inside a delivery frame (e.g. HOME MADE's brand
    rule "frame px = logo px + (158, 159) at 1920x1080", logo 1600x800).
    Returns a copy of `data` whose frame_width_m is the FRAME's width at the
    lock-up plane, plus the lens shift that puts the logo box where the rule
    says. logo_box_px = (x, y, w, h) in frame pixels; default: centred at
    5/6 of the frame width."""
    fw, fh = frame_px
    iw, ih = data["image_size"]
    if logo_box_px is None:
        w = fw * 5 / 6
        h = w * ih / iw
        logo_box_px = ((fw - w) / 2, (fh - h) / 2, w, h)
    x, y, w, h = logo_box_px
    d2 = dict(data)
    d2["frame_width_m"] = data["frame_width_m"] * fw / w
    d2["frame_px"] = [fw, fh]
    d2["logo_box_px"] = [x, y, w, h]
    # Blender shift is a fraction of the larger frame side; +x moves the view
    # right (content left), +y moves the view up (content down).
    cx, cy = x + w / 2, y + h / 2
    d2["shift"] = [(fw / 2 - cx) / max(fw, fh), (cy - fh / 2) / max(fw, fh)]
    return d2


def frame_brand(cam, bdata, lens=85.0, z_center=1.0, sensor=36.0, res=(480, 270)):
    """Lock-up camera for a brand frame from brand_frame_data(). Lens shift does
    not move the centre of projection, so ray_align(objs, bdata, lens) stays
    exact. Sets the render resolution to `res` (same aspect as frame_px)."""
    d = bdata["frame_width_m"] * lens / sensor
    c = cam.data
    c.type = "PERSP"
    c.sensor_fit = "HORIZONTAL"
    c.sensor_width = sensor
    c.lens = lens
    c.shift_x, c.shift_y = bdata["shift"]
    c.clip_start, c.clip_end = 0.01, d + 100
    cam.rotation_mode = "XYZ"
    cam.rotation_euler = (1.5707963267948966, 0, 0)
    cam.location = (0.0, -d, z_center)
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    return d
