"""Clean metallic emblem construction from 2D outlines (Blender 3.6+).

Pipeline (each step is a lesson from the audits):
1. Outline polygons in metres (outer CCW, holes CW) from shapes.py or from
   studio-identity-typography/scripts/logo_reconstruct.py (traced logo JSON).
2. Filled 2D curve, extruded WITHOUT curve bevel -> real mesh. Curve bevels
   round every edge equally; a mesh Bevel modifier lets corners stay crisp.
3. Bevel modifier: width ~1.5-3 % of the emblem height, 3 segments, angle
   limit 30 deg, harden normals -> continuous highlights along every edge.
4. Optional raised tiers (inner outline lifted forward): relief that reads in
   3D, instead of one flat plate ("stacked plates" critique, STARBOY).
5. Weighted Normal modifier keeps large flat faces flat-shaded.
Every emblem should then pass mesh_integrity.evaluate().
"""
import pathlib
import sys

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

import bpy  # noqa: E402

from starframe import bl  # noqa: E402

V41 = bpy.app.version >= (4, 1, 0)


def area_centroid(poly):
    """Polygon area centroid (vertex averages drift toward densely sampled curves)."""
    a = cx = cy = 0.0
    n = len(poly)
    for i in range(n):
        x0, y0 = poly[i]
        x1, y1 = poly[(i + 1) % n]
        c = x0 * y1 - x1 * y0
        a += c
        cx += (x0 + x1) * c
        cy += (y0 + y1) * c
    if abs(a) < 1e-12:
        return sum(p[0] for p in poly) / n, sum(p[1] for p in poly) / n
    return cx / (3 * a), cy / (3 * a)


def scale_poly(poly, k, center=None):
    if center is None:
        cx = sum(p[0] for p in poly) / len(poly)
        cy = sum(p[1] for p in poly) / len(poly)
    else:
        cx, cy = center
    return [(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in poly]


def solid(name, polys, depth, bevel_width=0.0, segments=3, angle_deg=30.0, profile=0.5, mat=None,
          z_offset=0.0, weighted_normals=True, rim_only=False, clean=False):
    """Extrude polygons to a closed solid with an optional mesh bevel.
    The solid's back face sits at z_offset, its front face at z_offset+depth
    (local Z = towards the viewer before the object is rotated upright)."""
    cu_obj = bl.curve_from_polys(name + "_curve", polys, extrude=depth / 2, bevel=0.0)
    o = bl.to_mesh(cu_obj, name)
    for v in o.data.vertices:  # curve extrude is symmetric about 0
        v.co.z += depth / 2 + z_offset
    if bevel_width > 0:
        m = o.modifiers.new("Bevel", "BEVEL")
        m.width = bevel_width
        m.segments = segments
        m.profile = profile
        m.limit_method = "ANGLE"
        m.angle_limit = __import__("math").radians(angle_deg)
        m.use_clamp_overlap = True
        m.harden_normals = True
        if rim_only:
            _rim_weights(o)
            m.limit_method = "WEIGHT"
    if (bevel_width > 0 or weighted_normals) and not V41:
        o.data.use_auto_smooth = True  # 3.6: harden/weighted normals need custom normals
        o.data.auto_smooth_angle = __import__("math").radians(angle_deg)
    if weighted_normals:
        w = o.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
        w.keep_sharp = True
    if clean and bevel_width > 0:
        apply_bevel_and_clean(o, dist=bevel_width * 0.005)
    for p in o.data.polygons:
        p.use_smooth = True
    if mat:
        bl.assign(o, mat)
    return o


def _rim_weights(o):
    """Bevel weight 1 on the front/back RIM edges only (cap face next to a side
    wall), 0 on the vertical corner edges. Traced outlines sample curves
    densely (0.6-1 mm edges on a 1 m HOME MADE logo); an ANGLE-limited 4 mm
    bevel also bevels every sharp vertical corner and collapses on the short
    edges: 81 degenerate faces, 10 doubled vertices, 55 self-intersecting pairs
    on 12 glyphs. Rim-only: 0 / 0 / 29 (measured 20 Nov 2026)."""
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bw = bm.edges.layers.bevel_weight.verify()
    for e in bm.edges:
        if len(e.link_faces) == 2:
            caps = [abs(f.normal.z) > 0.99 for f in e.link_faces]
            e[bw] = 1.0 if caps[0] != caps[1] else 0.0
    bm.to_mesh(o.data)
    bm.free()


def apply_bevel_and_clean(o, dist=2e-5):
    """Apply the bevel, then merge vertices closer than `dist` and dissolve
    degenerate geometry (the clamp leaves zero-width slivers). The object keeps
    no Bevel modifier afterwards (WeightedNormal stays)."""
    import bmesh
    dg = bpy.context.evaluated_depsgraph_get()
    keep = [m for m in o.modifiers if m.type != "BEVEL"]
    for m in keep:
        m.show_viewport = False
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    for m in keep:
        m.show_viewport = True
    for m in list(o.modifiers):
        if m.type == "BEVEL":
            o.modifiers.remove(m)
    old = o.data
    o.data = me
    bpy.data.meshes.remove(old)
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=dist)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=dist)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    if not V41:
        me.use_auto_smooth = True


def emblem(name, outer_polys, depth=0.08, bevel_frac=0.02, tiers=((0.62, 0.035),), mat=None, upright=True,
           back_tiers=True):
    """Emblem = base solid + raised inner tiers.
    tiers: sequence of (scale, extra_depth): each tier is the WHOLE outline
    (outer + holes) scaled about the outer's area centroid, standing
    extra_depth in front of the previous. back_tiers mirrors the tiers on the
    back so an emblem that turns has a designed reverse (the STARBOY ring's
    reverse was "never designed"). Scaling about a centroid is exact for
    convex/symmetric marks; on strongly concave outlines a tier can cross the
    base edge: check it (or inset the outline instead).
    Returns (root empty, parts)."""
    import math
    xs = [p[0] for poly in outer_polys for p in poly]
    ys = [p[1] for poly in outer_polys for p in poly]
    size = max(max(xs) - min(xs), max(ys) - min(ys))
    bw = bevel_frac * size
    root = bl.add_empty(name)
    parts = [solid(f"{name}_base", outer_polys, depth, bw, mat=mat)]
    z = depth
    c = area_centroid(outer_polys[0])
    zb = 0.0
    for i, (k, dz) in enumerate(tiers or ()):
        polys = [scale_poly(poly, k, c) for poly in outer_polys]
        parts.append(solid(f"{name}_tier{i + 1}", polys, dz, bw * 0.8, mat=mat, z_offset=z))
        z += dz
        if back_tiers:
            zb -= dz
            parts.append(solid(f"{name}_backtier{i + 1}", polys, dz, bw * 0.8, mat=mat, z_offset=zb))
    for p in parts:
        p.parent = root
    if upright:
        root.rotation_euler = (math.radians(90), 0, 0)
    return root, parts
