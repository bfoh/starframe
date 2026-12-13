"""Blender helpers (import inside Blender only). Targets Blender 3.6 LTS;
version-aware where 4.x renamed things (Principled BSDF sockets, AgX).

Conventions that came out of the STARBOY / HOME MADE audits:
- Bake every frame from the plan (LINEAR keys): F-curve auto handles must not
  re-interpret a timing curve (silent overshoot / drift).
- Export the plan (export_track) beside every render so QC measures what the
  scene did, not what a critic guesses.
- Render through render_frames(): per-frame timing log, free-disk guard,
  machine load recorded so benchmark numbers are honest.
- 'final' stage refuses to run without a Director approval in gates.json.
"""
import json
import math
import os
import platform
import shutil
import time

import bpy
import mathutils
from bpy_extras.object_utils import world_to_camera_view

V4 = bpy.app.version >= (4, 0, 0)

# Gold, linear-sRGB base colour for a metallic=1 Principled BSDF.
# physicallybased.info "Gold" `color` = [1.059, 0.773, 0.307] (optical data:
# refractiveindex.info Au, Babar); red clamped to 1.0 for a 3.6 Base Color.
# See references/SOURCES.md (3d-modeling-materials).
GOLD_LINEAR = (1.0, 0.773, 0.307)

# ------------------------------------------------------------------ scene

def reset(fps=24, frame_start=1, frame_end=48):
    """Empty the scene (works after --factory-startup) and set timing."""
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.cameras, bpy.data.lights,
                 bpy.data.curves, bpy.data.node_groups, bpy.data.images):
        for d in list(coll):
            if d.users == 0:
                coll.remove(d)
    sc = bpy.context.scene
    sc.render.fps = fps
    sc.render.fps_base = 1.0
    sc.frame_start, sc.frame_end = frame_start, frame_end
    sc.unit_settings.system = "METRIC"
    return sc


def link(obj, coll=None):
    (coll or bpy.context.scene.collection).objects.link(obj)
    return obj


def look_at(obj, target, roll_deg=0.0):
    """Point obj's -Z at target with world-up +Z (no unintended roll)."""
    d = mathutils.Vector(target) - obj.matrix_world.translation
    q = d.to_track_quat("-Z", "Y")
    if roll_deg:
        q = q @ mathutils.Quaternion((0, 0, 1), math.radians(roll_deg))
    obj.rotation_mode = "QUATERNION"
    obj.rotation_quaternion = q
    return q


def add_camera(name="Camera", lens=35.0, location=(0, -10, 2), target=(0, 0, 1), sensor=36.0, clip_end=5000):
    cam = bpy.data.cameras.new(name)
    cam.lens = lens
    cam.sensor_width = sensor
    cam.sensor_fit = "HORIZONTAL"
    cam.clip_end = clip_end
    obj = link(bpy.data.objects.new(name, cam))
    obj.location = location
    bpy.context.view_layer.update()
    look_at(obj, target)
    bpy.context.scene.camera = obj
    return obj


def add_empty(name, location=(0, 0, 0), display="PLAIN_AXES", size=0.5):
    o = bpy.data.objects.new(name, None)
    o.location = location
    o.empty_display_type = display
    o.empty_display_size = size
    return link(o)


def area_light(name, energy, location, target=(0, 0, 0), size=2.0, size_y=None, color=(1, 1, 1), spread_deg=180):
    L = bpy.data.lights.new(name, "AREA")
    L.energy = energy
    L.color = color
    if size_y is not None:
        L.shape = "RECTANGLE"
        L.size, L.size_y = size, size_y
    else:
        L.size = size
    if hasattr(L, "spread"):
        L.spread = math.radians(spread_deg)
    o = link(bpy.data.objects.new(name, L))
    o.location = location
    bpy.context.view_layer.update()
    look_at(o, target)
    return o


def spot_light(name, energy, location, target, spot_deg=20, blend=0.3, radius=0.02, color=(1, 1, 1)):
    L = bpy.data.lights.new(name, "SPOT")
    L.energy = energy
    L.color = color
    L.spot_size = math.radians(spot_deg)
    L.spot_blend = blend
    L.shadow_soft_size = radius
    o = link(bpy.data.objects.new(name, L))
    o.location = location
    bpy.context.view_layer.update()
    look_at(o, target)
    return o

# --------------------------------------------------------------- geometry

def mesh_obj(name, bm):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    return link(bpy.data.objects.new(name, me))


def box(name, size=(1, 1, 1), location=(0, 0, 0)):
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= size[0]; v.co.y *= size[1]; v.co.z *= size[2]
    o = mesh_obj(name, bm)
    o.location = location
    return o


def cylinder(name, radius=0.5, depth=2.0, location=(0, 0, 0), segments=32, smooth=True):
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segments,
                          radius1=radius, radius2=radius, depth=depth)
    if smooth:
        for f in bm.faces:
            f.smooth = len(f.verts) == 4
    o = mesh_obj(name, bm)
    o.location = location
    return o


def plane(name, size=10.0, location=(0, 0, 0), subdiv=0):
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=subdiv + 1, y_segments=subdiv + 1, size=size / 2)
    o = mesh_obj(name, bm)
    o.location = location
    return o


def curve_from_polys(name, polys, extrude=0.1, bevel=0.02, bevel_res=3, resolution=1, location=(0, 0, 0)):
    """Filled 2D curve from polygons (outer + holes, even-odd fill), extruded
    and bevelled: the standard way to turn a traced logo into a solid."""
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "2D"
    cu.fill_mode = "BOTH"
    cu.extrude = extrude
    cu.bevel_depth = bevel
    cu.bevel_resolution = bevel_res
    cu.resolution_u = resolution
    for poly in polys:
        sp = cu.splines.new("POLY")
        sp.points.add(len(poly) - 1)
        for p, (x, y) in zip(sp.points, poly):
            p.co = (x, y, 0.0, 1.0)
        sp.use_cyclic_u = True
    o = link(bpy.data.objects.new(name, cu))
    o.location = location
    return o


def to_mesh(obj, name=None, weld=True, weld_dist=1e-6):
    """Replace a curve/text object by a real mesh object (evaluated).

    weld=True merges coincident vertices and recalculates normals. Measured
    20 Nov 2026: a filled, extruded 2D curve converts to caps that are NOT
    welded to the side walls (duplicate verts, open edges); a Bevel modifier
    on that mesh self-intersects. Always weld before bevelling or checking."""
    import bmesh
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(obj.evaluated_get(dg))
    if weld:
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=weld_dist)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
    new = link(bpy.data.objects.new(name or obj.name + "_mesh", me))
    new.matrix_world = obj.matrix_world.copy()
    bpy.data.objects.remove(obj, do_unlink=True)
    if name:
        new.name = name
    return new


def checker_material(name="Ground", c1=(0.32, 0.32, 0.30), c2=(0.22, 0.22, 0.21), scale=20.0, roughness=0.8):
    """Low-contrast checker: gives the eye parallax cues (cheap, honest)."""
    m = principled(name, base=c1, roughness=roughness)
    nt = m.node_tree
    tex = nt.nodes.new("ShaderNodeTexChecker")
    tex.inputs["Color1"].default_value = (*c1, 1)
    tex.inputs["Color2"].default_value = (*c2, 1)
    tex.inputs["Scale"].default_value = scale
    nt.links.new(tex.outputs["Color"], _bsdf_input(nt.nodes["Principled BSDF"], "Base Color"))
    return m

# -------------------------------------------------------------- materials

def _bsdf_input(node, name):
    """Map 3.6 socket names to 4.x names where they changed."""
    ren = {"Specular": "Specular IOR Level", "Emission": "Emission Color",
           "Clearcoat": "Coat Weight", "Clearcoat Roughness": "Coat Roughness",
           "Subsurface": "Subsurface Weight", "Transmission": "Transmission Weight",
           "Sheen": "Sheen Weight"}
    if name in node.inputs:
        return node.inputs[name]
    if V4 and name in ren and ren[name] in node.inputs:
        return node.inputs[ren[name]]
    raise KeyError(f"Principled BSDF has no input {name!r} in Blender {bpy.app.version_string}")


def principled(name, base=(0.8, 0.8, 0.8), metallic=0.0, roughness=0.5, **inputs):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n = m.node_tree.nodes["Principled BSDF"]
    _bsdf_input(n, "Base Color").default_value = (*base[:3], 1.0)
    _bsdf_input(n, "Metallic").default_value = metallic
    _bsdf_input(n, "Roughness").default_value = roughness
    for k, v in inputs.items():
        sock = _bsdf_input(n, k.replace("_", " "))
        sock.default_value = (*v[:3], 1.0) if isinstance(v, (tuple, list)) and len(v) in (3, 4) and sock.type == "RGBA" else v
    return m


def gold(name="Gold", roughness=0.22, tint=1.0):
    """Physically based gold: metallic 1, measured base colour, low roughness.
    Metal gets its look from what it reflects, so light gold with large area
    sources / strip lights, never small point lights (see lighting skill)."""
    base = tuple(min(1.0, c * tint) for c in GOLD_LINEAR)
    return principled(name, base=base, metallic=1.0, roughness=roughness)


def clay(name="Clay", value=0.55, roughness=0.65):
    return principled(name, base=(value, value, value), metallic=0.0, roughness=roughness)


def emission(name, color=(1, 1, 1), strength=5.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*color, 1)
    e.inputs["Strength"].default_value = strength
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(e.outputs[0], o.inputs["Surface"])
    return m


def assign(obj, mat):
    if obj.data.materials:
        obj.data.materials[0] = mat
    else:
        obj.data.materials.append(mat)
    return obj


def world(color=(0.02, 0.02, 0.025), strength=1.0, horizon=None, zenith=None):
    """Plain or two-colour gradient world (horizon -> zenith by view height)."""
    w = bpy.context.scene.world or bpy.data.worlds.new("World")
    bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Strength"].default_value = strength
    if horizon and zenith:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position = 0.0
        ramp.color_ramp.elements[0].color = (*horizon, 1)
        ramp.color_ramp.elements[1].position = 0.6
        ramp.color_ramp.elements[1].color = (*zenith, 1)
        nt.links.new(tc.outputs["Generated"], sep.inputs[0])
        nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
        nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
    else:
        bg.inputs["Color"].default_value = (*color, 1)
    nt.links.new(bg.outputs[0], out.inputs["Surface"])
    return w

# ------------------------------------------------------------ animation

def bake(obj, frames, fn):
    """Key obj on every frame from fn(frame) -> dict(loc=, rot=quat|euler, scale=).

    Keys are LINEAR (the plan is already sampled per frame), so Blender's
    F-curve handles cannot add overshoot or drift between keys."""
    for f in frames:
        st = fn(f)
        if "loc" in st:
            obj.location = st["loc"]
            obj.keyframe_insert("location", frame=f)
        if "rot" in st:
            r = st["rot"]
            if isinstance(r, mathutils.Quaternion) or len(r) == 4:
                obj.rotation_mode = "QUATERNION"
                obj.rotation_quaternion = r
                obj.keyframe_insert("rotation_quaternion", frame=f)
            else:
                obj.rotation_mode = "XYZ"
                obj.rotation_euler = r
                obj.keyframe_insert("rotation_euler", frame=f)
        if "scale" in st:
            obj.scale = st["scale"]
            obj.keyframe_insert("scale", frame=f)
        if "lens" in st and obj.type == "CAMERA":
            obj.data.lens = st["lens"]
            obj.data.keyframe_insert("lens", frame=f)
    for data in (obj.animation_data, getattr(obj.data, "animation_data", None)):
        if data and data.action:
            for fc in data.action.fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = "LINEAR"


def bbox_world(obj):
    return [obj.matrix_world @ mathutils.Vector(c) for c in obj.bound_box]


def export_track(path, names, frames=None, scene=None, extra=None):
    """Write per-frame world matrices (+ lens, screen position, lowest point)
    for the named objects. This plan file is what deterministic QC reads."""
    sc = scene or bpy.context.scene
    frames = list(frames or range(sc.frame_start, sc.frame_end + 1))
    cam = sc.camera
    data = {"fps": sc.render.fps / sc.render.fps_base,
            "resolution": [sc.render.resolution_x, sc.render.resolution_y],
            "frames": frames, "blender": bpy.app.version_string, "objects": {}}
    for n in names:
        o = bpy.data.objects[n]
        data["objects"][n] = {"type": o.type, "matrix": []}
        if o.type == "CAMERA":
            data["objects"][n].update(lens=[], sensor_width=[])
        else:
            data["objects"][n].update(screen=[], min_z=[], center=[])
    for f in frames:
        sc.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get()
        for n in names:
            o = bpy.data.objects[n].evaluated_get(dg)
            rec = data["objects"][n]
            rec["matrix"].append([v for row in o.matrix_world for v in row])
            if o.type == "CAMERA":
                rec["lens"].append(o.data.lens)
                rec["sensor_width"].append(o.data.sensor_width)
            else:
                bb = bbox_world(o)
                c = sum(bb, mathutils.Vector()) / 8
                rec["center"].append(list(c))
                rec["min_z"].append(min(v.z for v in bb))
                if cam:
                    s = world_to_camera_view(sc, cam.evaluated_get(dg), c)
                    rec["screen"].append([s.x, s.y, s.z])
    if extra:
        data["extra"] = extra
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w") as fh:
        json.dump(data, fh)
    return path


def export_points(path, names, frames, max_pts=300):
    """Per-frame world-space vertex samples for clearance checks (npz)."""
    import numpy as np
    sc = bpy.context.scene
    out = {}
    for f in frames:
        sc.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get()
        for n in names:
            o = bpy.data.objects[n].evaluated_get(dg)
            me = o.to_mesh()
            vs = [o.matrix_world @ v.co for v in me.vertices]
            o.to_mesh_clear()
            step = max(1, len(vs) // max_pts)
            out.setdefault(n, []).append([list(v) for v in vs[::step]])
    # same mesh every frame -> fixed (frames, n, 3) float arrays, no pickling
    np.savez_compressed(path, frames=np.array(frames), **{k: np.array(v, dtype=float) for k, v in out.items()})
    return path

# --------------------------------------------------------------- stages

STAGES = {
    # cheapest picture that still shows staging, timing and camera
    "blocking":    dict(engine="CYCLES", res=(320, 180), samples=4, bounces=(2, 1, 1, 0, 0), denoise=True,
                        blur=False, clay=True, volume_step=4.0),
    # timing + weight + camera read; blur ON because blur changes how motion reads
    "motion":      dict(engine="CYCLES", res=(480, 270), samples=12, bounces=(4, 2, 2, 2, 0), denoise=True,
                        blur=True, clay=False, volume_step=2.0),
    # stills for materials / light; never a whole sequence
    "lookdev":     dict(engine="CYCLES", res=(960, 540), samples=96, bounces=(8, 3, 4, 4, 1), denoise=True,
                        blur=True, clay=False, volume_step=1.0),
    # only after Director approval recorded in gates.json
    "final":       dict(engine="CYCLES", res=(1920, 1080), samples=256, bounces=(12, 4, 6, 8, 2), denoise=True,
                        blur=True, clay=False, volume_step=1.0),
    # opt-in only: GPU (OpenGL) Workbench. The Director's 13 Nov 2026 instruction
    # says "Do not depend on ... GPU acceleration"; set SF_ALLOW_GPU_PREVIEW=1
    # only after the Director agrees. Tested working headless on 20 Nov 2026.
    "blocking_wb": dict(engine="BLENDER_WORKBENCH", res=(320, 180), samples=8, bounces=None, denoise=False,
                        blur=False, clay=True, volume_step=None),
}


def _scene_has_volumes():
    for m in bpy.data.materials:
        if m.users and m.use_nodes and m.node_tree:
            for n in m.node_tree.nodes:
                if n.type == "OUTPUT_MATERIAL" and n.inputs["Volume"].is_linked:
                    return True
    return False


def _director_approved(stage):
    g = os.environ.get("SF_GATES")
    if not g or not os.path.exists(g):
        return False, "SF_GATES not set to a production gates.json"
    with open(g) as fh:
        gates = json.load(fh)
    st = gates.get("stages", {}).get(stage, {})
    ok = st.get("director_approval", {}).get("approved") is True and st.get("director_approval", {}).get("quote")
    return bool(ok), g


def guard_resolution(scene=None):
    """Refuse to render at >= 1920 wide or >= 1080 high (effective size, after
    resolution_percentage) without the Director's recorded 'final' approval.
    Called right before every render, so changing the resolution after
    set_stage cannot bypass the gate."""
    sc = scene or bpy.context.scene
    pct = sc.render.resolution_percentage / 100.0
    w, h = int(round(sc.render.resolution_x * pct)), int(round(sc.render.resolution_y * pct))
    if w >= 1920 or h >= 1080:
        ok, where = _director_approved("final")
        if not ok:
            raise PermissionError(f"render at {w}x{h} refused: full resolution needs the Director's recorded "
                                  f"'final' approval ({where})")
    return w, h


def set_stage(stage, scene=None, res=None, samples=None):
    """Apply a render stage preset. Returns the applied settings (log them)."""
    sc = scene or bpy.context.scene
    p = dict(STAGES[stage])
    if stage == "final":
        ok, where = _director_approved("final")
        if not ok:
            raise PermissionError(f"final render refused: no Director approval for 'final' in {where}")
    if stage == "blocking_wb" and os.environ.get("SF_ALLOW_GPU_PREVIEW") != "1":
        raise PermissionError("Workbench preview uses the GPU; Director instruction of 13 Nov 2026 requires "
                              "Cycles CPU unless they agree. Set SF_ALLOW_GPU_PREVIEW=1 after approval.")
    if res:
        p["res"] = res
    if samples:
        p["samples"] = samples
    if stage != "final" and (p["res"][0] >= 1920 or p["res"][1] >= 1080):
        # no full-resolution render through a cheaper preset either
        ok, where = _director_approved("final")
        if not ok:
            raise PermissionError(f"{p['res'][0]}x{p['res'][1]} refused: full resolution needs the Director's "
                                  f"recorded 'final' approval ({where})")
    r = sc.render
    r.engine = p["engine"]
    r.resolution_x, r.resolution_y = p["res"]
    r.resolution_percentage = 100
    r.use_motion_blur = p["blur"]
    if p["blur"]:
        r.motion_blur_shutter = 0.5  # 180-degree shutter
    if p["engine"] == "CYCLES":
        c = sc.cycles
        c.device = "CPU"
        c.samples = p["samples"]
        c.use_adaptive_sampling = True
        c.adaptive_threshold = 0.05 if stage in ("blocking", "motion") else 0.01
        c.use_denoising = p["denoise"]
        if p["denoise"]:
            c.denoiser = "OPENIMAGEDENOISE"
        mx, diff, gloss, trans, vol = p["bounces"]
        c.max_bounces, c.diffuse_bounces, c.glossy_bounces = mx, diff, gloss
        c.transmission_bounces, c.volume_bounces = trans, vol
        c.caustics_reflective = c.caustics_refractive = False
        c.blur_glossy = 1.0
        c.volume_step_rate = p["volume_step"]
        r.use_persistent_data = True  # keep BVH between frames of a sequence
    else:
        sh = sc.display.shading
        sh.light = "STUDIO"
        sh.color_type = "MATERIAL" if not p["clay"] else "SINGLE"
        sc.display.render_aa = "8"
    vl = bpy.context.view_layer
    if p["clay"] and _scene_has_volumes():
        # A global material override turns volume-only materials into opaque
        # surfaces (20 Nov 2026: the projector beam rendered as a grey solid
        # cone that blocked its own light). Keep real materials instead.
        p["clay"] = False
        p["note"] = "volumes present: clay override disabled"
    if p["clay"] and p["engine"] == "CYCLES":
        m = bpy.data.materials.get("SF_Clay") or clay("SF_Clay")
        vl.material_override = m
    else:
        vl.material_override = None
    vt = sc.view_settings
    try:
        vt.view_transform = "AgX" if V4 else "Filmic"
        vt.look = ("AgX - Medium High Contrast" if V4 else "Medium High Contrast")
    except TypeError as e:  # look names differ between versions: say so, never fail silently
        print(f"SF_WARN view transform/look not set ({e}); colour management left at "
              f"{vt.view_transform!r}/{vt.look!r}", flush=True)
    r.image_settings.file_format = "PNG"
    r.image_settings.color_mode = "RGBA" if r.film_transparent else "RGB"
    r.image_settings.compression = 15
    p["stage"] = stage
    p["blender"] = bpy.app.version_string
    return p


def render_frames(out_dir, frames=None, scene=None, prefix="f", min_free_gb=None, settings=None):
    """Render frames one by one with per-frame timing and a free-disk guard.

    Writes out_dir/render_log.json. Stops (does not crash) when free space
    falls under min_free_gb (default env SF_MIN_FREE_GB or 3 GB): a STARBOY
    render once filled the disk at frame 806.
    """
    sc = scene or bpy.context.scene
    guard_resolution(sc)
    frames = list(frames or range(sc.frame_start, sc.frame_end + 1))
    min_free_gb = float(min_free_gb or os.environ.get("SF_MIN_FREE_GB", 3))
    os.makedirs(out_dir, exist_ok=True)
    log = {"settings": settings, "blender": bpy.app.version_string, "machine": platform.processor() or platform.machine(),
           "load_start": os.getloadavg(), "frames": [], "stopped": None}
    t_all = time.time()
    for f in frames:
        free = shutil.disk_usage(out_dir).free / 1e9
        if free < min_free_gb:
            log["stopped"] = f"free disk {free:.1f} GB < {min_free_gb} GB at frame {f}"
            print("SF_STOP", log["stopped"])
            break
        sc.frame_set(f)
        sc.render.filepath = os.path.join(out_dir, f"{prefix}{f:04d}.png")
        t = time.time()
        bpy.ops.render.render(write_still=True)
        dt = time.time() - t
        log["frames"].append({"frame": f, "seconds": round(dt, 3)})
        print(f"SF_FRAME {f} {dt:.2f}s", flush=True)
    log["total_seconds"] = round(time.time() - t_all, 2)
    log["load_end"] = os.getloadavg()
    secs = [x["seconds"] for x in log["frames"]]
    if secs:
        s = sorted(secs)
        log["median_s_per_frame"] = s[len(s) // 2]
        log["first_frame_s"] = secs[0]
    with open(os.path.join(out_dir, "render_log.json"), "w") as fh:
        json.dump(log, fh, indent=1)
    return log


def save(path):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=path, compress=True)
    return path


def args_after_dashes():
    import sys
    return sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
