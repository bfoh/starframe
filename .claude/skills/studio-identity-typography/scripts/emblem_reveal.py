"""Monumental emblem reveal + geometry inspection (Blender 3.6, brand-agnostic).

build_parts(data, parts, depth, bevel)   traced glyphs -> solids with a depth
        PER PART (fractions of logo height), front faces on the lock-up plane
        y = 0, bevelled front AND back (a designed back, not a raw cap).
        Front planes stay coplanar so ray_align keeps the lock-up exact.
pivot(objs)            Empty at the parts' centre (mid-depth); parts parented
turntable(piv, ...)    yaw about the vertical axis, eased, ending EXACTLY at 0
inspection(...)        orthographic views at given yaws with face-class
        emission materials (front / wall / back by LOCAL normal) -> PNGs that
        view_qc.py measures: front view shows no walls, the rear is the mirror
        of the front, three-quarter views show thickness.
loop_turntable(...)    360 deg inspection loop with a clean seam: frames
        1..N rendered, pose N+1 == pose 1 (blender-skills loop-seam rule,
        re-implemented; that repo has no licence, so no code was copied)
"""
import math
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
import logo_to_3d as L3  # noqa: E402
from starframe import bl  # noqa: E402
from starframe import easing as E  # noqa: E402


def build_parts(data, parts, depth, bevel=0.006, mat=None, z_center=1.0, default_depth=0.04):
    """parts {name: glyph index}; depth {name: fraction of logo height}."""
    H = data["height_m"]
    up = mathutils.Euler((math.pi / 2, 0, 0)).to_matrix().to_4x4()
    out = {}
    for name, i in parts.items():
        g = data["glyphs"][i]
        polys = [[tuple(p) for p in poly] for poly in g["polys"]]
        cx = sum(p[0] for p in polys[0]) / len(polys[0])
        cy = sum(p[1] for p in polys[0]) / len(polys[0])
        local = [[(x - cx, y - cy) for x, y in poly] for poly in polys]
        dpt = depth.get(name, default_depth) * H
        bw = min(bevel * H, 0.25 * L3.stroke_width(local))
        o = EB.solid(name, local, dpt, bw, mat=mat, z_offset=-dpt, rim_only=True, clean=True)
        o.matrix_world = mathutils.Matrix.Translation((cx, 0.0, cy + z_center)) @ up
        out[name] = o
    return out


def pivot(objs, name="EmblemPivot"):
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ mathutils.Vector(c) for o in objs for c in o.bound_box]
    lo = mathutils.Vector([min(p[k] for p in pts) for k in range(3)])
    hi = mathutils.Vector([max(p[k] for p in pts) for k in range(3)])
    c = (lo + hi) / 2
    e = bl.add_empty(name, tuple(c))
    bpy.context.view_layer.update()
    for o in objs:
        M = o.matrix_world.copy()
        o.parent = e
        o.matrix_parent_inverse = e.matrix_world.inverted()
        o.matrix_world = M
    return e, (lo, hi)


def turntable(piv, frames, f0, f1, yaw_from, yaw_to=0.0, timing="min_jerk"):
    """Yaw the pivot from yaw_from to yaw_to (deg) between f0 and f1; the
    pivot's rest yaw is 0 so the last pose is exactly the lock-up."""
    cv = E.CURVES[timing] if isinstance(timing, str) else timing
    piv.rotation_mode = "XYZ"
    for f in frames:
        u = 0.0 if f <= f0 else 1.0 if f >= f1 else cv((f - f0) / (f1 - f0))
        piv.rotation_euler = (0.0, 0.0, math.radians(yaw_from + (yaw_to - yaw_from) * u))
        piv.keyframe_insert("rotation_euler", frame=f)
    for fc in piv.animation_data.action.fcurves:
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"


def loop_turntable(piv, n_frames, start=1):
    """360 deg in n_frames: frame start+k has yaw 360*k/n; render start..start+n-1
    (the pose at start+n equals start, so the loop seam has no repeated frame)."""
    piv.rotation_mode = "XYZ"
    for k in range(n_frames + 1):
        piv.rotation_euler = (0.0, 0.0, math.radians(360.0 * k / n_frames))
        piv.keyframe_insert("rotation_euler", frame=start + k)
    for fc in piv.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
    return list(range(start, start + n_frames))


def class_materials():
    return [bl.emission(f"SF_{n}", c, 1.0) for n, c in
            (("Front", (1, 0, 0)), ("Wall", (0, 1, 0)), ("Back", (0, 0, 1)))]


def assign_classes(objs, mats, front_nz=0.3):
    saved = {}
    for o in objs:
        saved[o.name] = ([m for m in o.data.materials], [p.material_index for p in o.data.polygons])
        o.data.materials.clear()
        for m in mats:
            o.data.materials.append(m)
        for p in o.data.polygons:
            p.material_index = 0 if p.normal.z >= front_nz else 2 if p.normal.z <= -front_nz else 1
    return saved


def restore(objs, saved):
    for o in objs:
        mats, idx = saved[o.name]
        o.data.materials.clear()
        for m in mats:
            o.data.materials.append(m)
        for p, i in zip(o.data.polygons, idx):
            p.material_index = i


def inspection(objs, piv, bounds, out_dir, yaws=(0, 35, 90, 145, 180), res=(480, 270), mode="classes"):
    """Orthographic views of the emblem at each yaw (pivot rotation).
    mode="classes": emission front/wall/back colours, transparent film (for
    view_qc). mode="clay": clay + current lights (for the Director's eye)."""
    sc = bpy.context.scene
    lo, hi = bounds
    c = (lo + hi) / 2
    span = max(hi.x - lo.x, hi.z - lo.z, hi.y - lo.y) * 1.25
    main_cam = sc.camera                    # bl.add_camera makes the new camera active: keep the shot camera
    cam = bpy.data.objects.get("SF_InspectCam") or bl.add_camera("SF_InspectCam")
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = span * max(res) / min(res)      # the SHORT side of the frame spans `span`
    cam.location = (c.x, c.y - 20.0, c.z)
    # bl.add_camera aims with a quaternion; without switching the mode, rotation_euler is ignored
    # (v1 of the HOME MADE benchmark: views tilted 5.7 deg, emblem 2 m out of frame, every view empty)
    cam.rotation_mode = "XYZ"
    cam.rotation_euler = (math.pi / 2, 0, 0)
    cam.data.clip_end = 100
    keep = dict(cam=main_cam, rx=sc.render.resolution_x, ry=sc.render.resolution_y, film=sc.render.film_transparent,
                smp=sc.cycles.samples, rot=piv.rotation_euler.copy(), ovr=bpy.context.view_layer.material_override,
                look=sc.view_settings.look, vt=sc.view_settings.view_transform, cm=sc.render.image_settings.color_mode,
                dn=sc.cycles.use_denoising, mb=sc.render.use_motion_blur)
    hidden = {}
    if mode == "classes":
        mats = class_materials()
        saved = assign_classes(objs, mats)
        for o in sc.objects:                   # only the emblem: no gate volume, no lights matter
            if o.type == "MESH" and o not in objs:
                hidden[o.name] = o.hide_render
                o.hide_render = True
        sc.render.film_transparent = True
        sc.render.image_settings.color_mode = "RGBA"       # view_qc reads coverage from alpha
        sc.view_settings.view_transform = "Standard"
        sc.view_settings.look = "None"
        sc.cycles.samples = 16
        # measurement views must not depend on the stage: denoising and blur soften the
        # alpha edge (motion-stage views differed by 130-160 edge px, 1.4 points of
        # mirror IoU, from the same geometry rendered without them; 20 Nov 2026)
        sc.cycles.use_denoising = False
        sc.render.use_motion_blur = False
    else:
        bpy.context.view_layer.material_override = bpy.data.materials.get("SF_Clay") or bl.clay("SF_Clay")
        sc.cycles.samples = 24
    sc.camera = cam
    sc.render.resolution_x, sc.render.resolution_y = res
    act = piv.animation_data.action if piv.animation_data else None
    if act:
        piv.animation_data.action = None
    paths = {}
    try:
        for y in yaws:
            piv.rotation_euler = (0.0, 0.0, math.radians(y))
            p = str(pathlib.Path(out_dir) / f"{mode}_yaw{int(y):03d}.png")
            sc.render.filepath = p
            bl.guard_resolution(sc)
            bpy.ops.render.render(write_still=True)
            paths[y] = p
    finally:
        if act:
            piv.animation_data.action = act
        piv.rotation_euler = keep["rot"]
        if mode == "classes":
            restore(objs, saved)
            for n, h in hidden.items():
                sc.objects[n].hide_render = h
        sc.camera = keep["cam"]
        sc.render.resolution_x, sc.render.resolution_y = keep["rx"], keep["ry"]
        sc.render.film_transparent = keep["film"]
        sc.cycles.samples = keep["smp"]
        bpy.context.view_layer.material_override = keep["ovr"]
        sc.view_settings.view_transform = keep["vt"]
        sc.view_settings.look = keep["look"]
        sc.render.image_settings.color_mode = keep["cm"]
        sc.cycles.use_denoising = keep["dn"]
        sc.render.use_motion_blur = keep["mb"]
    return paths
