"""OFFICIAL TIPSY TV, Pilot 001, PROOF 04 "The Revelation Chamber": blocking scene (Workbench previews).

Proof 04 adds the environment solids of chamber.py (plaza on the plane through C and the baselines, terraces,
processional stair, foundations, rear mass) and per-letter depth gains. Everything below is Proof 03 unless noted.

The five C2 letters are built exactly as in Proof 02 (same script, same outlines, same bevels), then each is
moved by its layout transform (conv_layout.py: shear + homothety about the hero camera centre) onto its own
pier. From the hero viewpoint they compose the wordmark; from anywhere else they do not. Nothing moves except
the camera.

    SF_ALLOW_GPU_PREVIEW=1 blender36 -b --factory-startup --python-exit-code 1 --python p03_scene.py -- \
        --out DIR --stage blocking_wb --render 1 [--res 640x360] \
        --opt layout=layouts/A/layout.json --opt cam=camera/A/camera_plan.json --opt look=wb_clay|wb_id|wb_study \
        [--opt frames=every2 | 144,200,...] [--opt hero=1]

look=wb_clay   Workbench studio light, shadows and cavity; letters light grey, piers darker, navy floor and sky
look=wb_id     flat ID colours, no anti-aliasing, Standard view transform: letter FRONT i = (40(i+1), 0, 0),
               letter sides/back i = (0, 40(i+1), 0), pier i = (0, 0, 40(i+1)), floor and world black
look=wb_study  like wb_clay but each letter tinted (internal inspection only, never for blind viewers)
anamorph=T:sx:sz,...  exploratory slanted end faces (image from C unchanged)
piers=0        no piers (letters float; design comparison only)
hero=1         ignore cam=: render one frame from the layout's hero camera (for the silhouette check)
"""
import json
import math
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve()
ROOT = next(p for p in HERE.parents if (p / "lib" / "starframe").is_dir())
sys.path.insert(0, str(ROOT / "lib"))
sys.path.insert(0, str(ROOT / "productions" / "tipsy_proof02" / "scripts"))
sys.path.insert(0, str(HERE.parent))

import bpy  # noqa: E402
import bmesh  # noqa: E402
import mathutils  # noqa: E402

import p02_scene as P2  # noqa: E402  (same letter builder as Proof 02)
from starframe import bl, demo  # noqa: E402

NAMES = ["T", "I", "P", "S", "Y"]
SENSOR = 36.0


def srgb_to_lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def mat(name, rgb, linear=False):
    m = bpy.data.materials.new(name)
    col = rgb if linear else tuple(srgb_to_lin(x) for x in rgb)
    m.diffuse_color = (*col, 1.0)
    m.use_nodes = False
    return m


def box_from_corners(name, corners):
    """corners: 8 points ordered x(lo,hi) * y(lo,hi) * z(lo,hi) (index = ix*4 + iy*2 + iz)."""
    me = bpy.data.meshes.new(name + "_mesh")
    faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me.from_pydata([tuple(c) for c in corners], [], faces)
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    return o


def classify(o, front_zone):
    """Face class in the REFERENCE frame (before the layout transform): 1 front (cap + front rim bevel),
    2 back, 0 sides. Same rule as Proof 02's ID pass."""
    mw = o.matrix_world
    rot = mw.to_3x3()
    cls = []
    for p in o.data.polygons:
        n = (rot @ p.normal).normalized()
        c = mw @ p.center
        cls.append(1 if (n.y < -0.1 and c.y < front_zone) else (2 if n.y > 0.995 else 0))
    return cls


def build(a):
    o = a.opts
    lay = json.load(open(o["layout"]))
    H = lay["H"]
    look = o.get("look", "wb_clay")
    ref = json.load(open(lay["ref"]))
    src = pathlib.Path(ref["source"])
    data = P2.P1.load_letters(str(src), H)
    depth_h = lay["depth_ref_m"] / H
    bevel_h = lay["bevel_m"] / H
    if o.get("hero") == "1":
        f0 = f1 = 1
        cam_plan = None
    else:
        cam_plan = json.load(open(o["cam"]))
        f0, f1 = cam_plan["frames"][0]["f"], cam_plan["frames"][-1]["f"]
    bl.reset(fps=24, frame_start=f0, frame_end=f1)
    letters = P2.build_letters(data, H, depth_h, bevel_h, mode="plan")
    # Blender object transforms are loc/rot/scale only: a sheared matrix_world is silently decomposed (the first
    # hero test, 22 Nov 2026, rendered the T and I leaning ~7 deg). So the full transform is baked into the mesh:
    # evaluated mesh -> reference world (Proof 02 frame) -> classify faces there -> layout transform M.
    dg = bpy.context.evaluated_depsgraph_get()
    classes = []
    anam = {}
    for item in filter(None, o.get("anamorph", "").split(",")):      # e.g. T:-1.4:0,P:1.6:0
        n_, a_, b_ = item.split(":")
        anam[n_] = (float(a_), float(b_))
    for L in letters:
        me = bpy.data.meshes.new_from_object(L.evaluated_get(dg))
        me.transform(L.matrix_world)
        L.modifiers.clear()
        old = L.data
        L.data = me
        bpy.data.meshes.remove(old)
        L.matrix_world = mathutils.Matrix.Identity(4)
        classes.append(classify(L, 1.05 * bevel_h * H + 0.02))
        if me.has_custom_normals:
            with bpy.context.temp_override(object=L, active_object=L, selected_objects=[L]):
                bpy.ops.mesh.customdata_custom_splitnormals_clear()
        if lay.get("extrusion") == "cone":
            C = mathutils.Vector(lay["hero"]["loc"])
            D = -C.y
            k = lay["letters"][L.name]["k"]
            # optional anamorphic face tilt (exploratory): every point still moves only along its own ray from C, so
            # the image from C is unchanged; the end faces become slanted surfaces t = 1 + (y + sx(x-xc) + sz(z-zc))/D
            gi = lay["letters"][L.name].get("gain", D and lay["depth_ref_m"] / D)
            dref = lay["depth_ref_m"]
            sx, sz = anam.get(L.name, (0.0, 0.0))
            xs_ = [v.co.x for v in me.vertices]
            zs_ = [v.co.z for v in me.vertices]
            xc_, zc_ = 0.5 * (min(xs_) + max(xs_)), 0.5 * (min(zs_) + max(zs_))
            for v in me.vertices:
                p = v.co
                t = 1.0 + (p.y + sx * (p.x - xc_) + sz * (p.z - zc_)) / dref * gi
                v.co = C + k * t * (mathutils.Vector((p.x, 0.0, p.z)) - C)
        else:
            me.transform(mathutils.Matrix(lay["letters"][L.name]["M"]))
        me.use_auto_smooth = True
        me.auto_smooth_angle = math.radians(35)
        me.name = L.name + "_mesh"
        me.update()
    want_piers = lay.get("piers", True) and o.get("piers") != "0"
    piers = [box_from_corners("Pier_" + n, lay["letters"][n]["pier_corners"]) for n in NAMES] if want_piers else []
    env = [(sd["role"], box_from_corners(sd["name"], sd["corners"])) for sd in lay.get("env", [])]
    fz = lay.get("env_info", {}).get("floor_z", lay["floor_z"])
    floor = bl.plane("Floor", size=600 * H, location=(0, 0, fz))

    # ---------------- looks (Workbench reads material diffuse_color in MATERIAL colour mode)
    if look == "wb_id":
        black = mat("ID_black", (0, 0, 0))
        for i, L in enumerate(letters):
            me = L.data
            me.materials.clear()
            v = 40 * (i + 1) / 255.0
            for m in (mat(f"ID_side_{i}", (0, v, 0)), mat(f"ID_front_{i}", (v, 0, 0)), mat(f"ID_back_{i}", (0, v, 0))):
                me.materials.append(m)
            for p, c in zip(me.polygons, classes[i]):
                p.material_index = c
        for i, pz in enumerate(piers):
            bl.assign(pz, mat(f"ID_pier_{i}", (0, 0, 40 * (i + 1) / 255.0)))
        envm = mat("ID_env", (0, 0, 250 / 255.0))
        for _, eo in env:
            bl.assign(eo, envm)
        bl.assign(floor, black)
        bpy.context.scene.world = bpy.context.scene.world or bpy.data.worlds.new("W")
        bpy.context.scene.world.color = (0, 0, 0)
    else:
        tint = {"T": (0.85, 0.55, 0.50), "I": (0.85, 0.80, 0.50), "P": (0.55, 0.80, 0.55),
                "S": (0.55, 0.68, 0.88), "Y": (0.78, 0.58, 0.85)}
        clay = mat("WB_letter", (0.80, 0.80, 0.78))
        for L in letters:
            me = L.data
            me.materials.clear()
            me.materials.append(mat("WB_" + L.name, tint[L.name]) if look == "wb_study" else clay)
            for p in me.polygons:
                p.material_index = 0
        pm = mat("WB_pier", (0.34, 0.36, 0.42))
        for pz in piers:
            bl.assign(pz, pm)
        # two-value blocking: letters light clay, architecture a darker clay (value study, not look-dev)
        envcol = {"plaza": (0.30, 0.31, 0.35), "terrace": (0.33, 0.34, 0.38), "stair": (0.37, 0.38, 0.42),
                  "rearmass": (0.24, 0.25, 0.29), "foundation": (0.34, 0.36, 0.42),
                  "forecourt": (0.30, 0.31, 0.35), "backstair": (0.37, 0.38, 0.42),
                  "wall": (0.27, 0.28, 0.32), "fin": (0.33, 0.34, 0.38),
                  "backdrop": (0.22, 0.23, 0.27), "flank": (0.25, 0.26, 0.30)}
        envmats = {r: mat("WB_" + r, c) for r, c in envcol.items()}
        for role, eo in env:
            bl.assign(eo, envmats.get(role, pm))
        bl.assign(floor, mat("WB_floor", (0.05, 0.07, 0.13)))
        bpy.context.scene.world = bpy.context.scene.world or bpy.data.worlds.new("W")
        bpy.context.scene.world.color = tuple(srgb_to_lin(x) for x in (0.06, 0.09, 0.17))

    # ---------------- camera
    cam = bl.add_camera("Camera", lens=40.0, sensor=SENSOR, clip_end=800 * H)
    cam.data.clip_start = 0.1
    cam.data.sensor_fit = "HORIZONTAL"
    frames = list(range(f0, f1 + 1))
    if cam_plan is None:
        h = lay["hero"]
        q = mathutils.Euler((math.pi / 2 + math.radians(h["pitch_deg"]), 0, -math.radians(h["heading_deg"])), "XYZ")
        bl.bake(cam, frames, lambda f: {"loc": tuple(h["loc"]), "rot": q.to_quaternion(), "lens": float(h["lens"])})
        cam.data.shift_y = h.get("shift_y", 0.0)
        cam.data.shift_x = h.get("shift_x", 0.0)
    else:
        rows = {r["f"]: r for r in cam_plan["frames"]}
        prev = [None]

        def at(f):
            r = rows[f]
            q = mathutils.Quaternion(r["quat"])
            if prev[0] is not None and q.dot(prev[0]) < 0:
                q = -q
            prev[0] = q
            return {"loc": tuple(r["loc"]), "rot": q, "lens": float(r["lens"])}
        bl.bake(cam, frames, at)
        for f in frames:
            cam.data.shift_y = rows[f].get("shift_y", 0.0)
            cam.data.keyframe_insert("shift_y", frame=f)
    bpy.context.scene.camera = cam

    def after_stage(args):
        sc = bpy.context.scene
        sh = sc.display.shading
        sh.color_type = "MATERIAL"
        sc.view_settings.view_transform = "Standard"
        sc.view_settings.look = "None"
        if look == "wb_id":
            sh.light = "FLAT"
            sh.show_shadows = False
            sh.show_cavity = False
            sc.display.render_aa = "OFF"
        else:
            sh.light = "STUDIO"
            sh.show_shadows = o.get("shadows", "0") == "1"   # off by default: stencil shadows streak large faces (VERIFIED 22 Nov 2026)
            sh.shadow_intensity = 0.55
            sh.show_cavity = o.get("cavity", "1") == "1"
            # world-space studio light (Proof 04): up-facing treads and camera-facing risers get different values,
            # so steps and terraces read in a grey blocking pass
            sh.use_world_space_lighting = o.get("worldlight", "0") == "1"   # tested 22 Nov: darker letters, hotspots
            sh.studiolight_rotate_z = math.radians(float(o.get("light_rot", "35")))
            sh.cavity_type = "WORLD"
            sh.cavity_ridge_factor = 0.6
            sh.cavity_valley_factor = 1.0
            sh.show_specular_highlight = True
            sc.display.light_direction = (-0.45, -0.35, 0.82)      # from the upper right, slightly front
            sc.display.shadow_shift = float(o.get("shadow_shift", "0.05"))
            sc.display.shadow_focus = float(o.get("shadow_focus", "0.0"))
            sc.display.render_aa = "8"

    spec = {"name": "tipsy_proof04_" + lay["name"], "track": ["Camera"], "frames": frames,
            "extra": {"layout": o["layout"], "look": look, "cam": o.get("cam"), "hero": o.get("hero", "0")},
            "after_stage": after_stage, "qc": []}
    if o.get("frames"):
        fl = o["frames"]
        if fl.startswith("every"):
            k = int(fl[5:])
            want = set(range(f0, f1 + 1, k)) | {f1}
        else:
            want = {int(x) for x in fl.split(",")}
        spec["render_frames"] = sorted(f for f in want if f0 <= f <= f1)
    return spec


if __name__ == "__main__":
    demo.main(build)
