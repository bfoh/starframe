"""Dimensional lettering: text -> one watertight, bevelled mesh per letter
(Blender 3.6+). Origins sit at each letter's bottom-centre and the final
layout position is returned, so animation can land every letter exactly.

Fonts: Blender's built-in font is used by default (bundled with Blender, free
licence). Pass font_path for a licensed font; never copy a client's font into
the shared library. For a logo wordmark use studio-identity-typography
(traced outlines), not a font.
"""
import pathlib
import sys

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

import bmesh  # noqa: E402
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402

from starframe import bl  # noqa: E402


def text_mesh(text, size=1.0, extrude=0.06, bevel=0.008, bevel_res=2, font_path=None, spacing=1.0, name="Word"):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = text
    cu.size = size
    cu.extrude = extrude
    cu.bevel_depth = bevel
    cu.bevel_resolution = bevel_res
    cu.align_x = "CENTER"
    cu.space_character = spacing
    if font_path:
        cu.font = bpy.data.fonts.load(font_path)
    o = bl.link(bpy.data.objects.new(name, cu))
    return bl.to_mesh(o, name + "_mesh")


def _islands(bm):
    seen, out = set(), []
    for v in bm.verts:
        if v.index in seen:
            continue
        stack, isl = [v], []
        seen.add(v.index)
        while stack:
            x = stack.pop()
            isl.append(x)
            for e in x.link_edges:
                o = e.other_vert(x)
                if o.index not in seen:
                    seen.add(o.index)
                    stack.append(o)
        out.append(isl)
    return out


def split_letters(word_obj, prefix="L", tol=1e-4):
    """Split a word mesh into letters: connected islands grouped by x-overlap
    (so an i's dot stays with its stem). Returns [(obj, final_location)]
    sorted left to right; each object's origin = its bottom-centre."""
    bm = bmesh.new()
    bm.from_mesh(word_obj.data)
    bm.verts.ensure_lookup_table()
    isl = _islands(bm)
    groups = []
    for verts in isl:
        xs = [v.co.x for v in verts]
        groups.append([min(xs), max(xs), [v.index for v in verts]])
    groups.sort(key=lambda g: g[0])
    merged = []
    for g in groups:
        # merge only when one island lies mostly WITHIN the other's x-range
        # (an i's dot, an accent). Kerned neighbours (A next to V) overlap a
        # little and must stay separate: found 20 Nov 2026 when "FRAME"
        # split into four letters.
        if merged:
            m = merged[-1]
            ov = min(m[1], g[1]) - max(m[0], g[0])
            narrow = max(min(m[1] - m[0], g[1] - g[0]), tol)
            if ov > 0 and ov / narrow > 0.6:
                m[1] = max(m[1], g[1])
                m[2] += g[2]
                continue
        merged.append(g)
    letters = []
    mw = word_obj.matrix_world.copy()
    for k, (_, _, idx) in enumerate(merged):
        keep = set(idx)
        b2 = bm.copy()
        b2.verts.ensure_lookup_table()
        bmesh.ops.delete(b2, geom=[v for v in b2.verts if v.index not in keep], context="VERTS")
        co = [v.co for v in b2.verts]
        # text is built in the XY plane: bottom-centre = (mid X, min Y, 0)
        origin = Vector(((min(c.x for c in co) + max(c.x for c in co)) / 2, min(c.y for c in co), 0.0))
        for v in b2.verts:
            v.co -= origin
        me = bpy.data.meshes.new(f"{prefix}{k}")
        b2.to_mesh(me)
        b2.free()
        o = bl.link(bpy.data.objects.new(f"{prefix}{k}", me))
        o.matrix_world = mw
        o.location = mw @ origin
        letters.append((o, tuple(o.location)))
    bm.free()
    bpy.data.objects.remove(word_obj, do_unlink=True)
    return letters
