"""H04 motion proof (Director's H04 order, Part 3): bake one continuous camera from a route_h04.py plan and render a
cheap blocking preview of A -> B -> C.

    SF_ALLOW_GPU_PREVIEW=1 blender36 -b --factory-startup --python-exit-code 1 --python motion_h04.py -- \
        --plan motion/H04_M1/cam_plan.json --out motion/H04_M1/wb --look wb|id [--res 640x360] [--every 1]

look=wb  Workbench (GPU/OpenGL), studio light with cast shadows, VALUE-CODED colours (not the lit look): ivory fronts,
         champagne bevels, dark graphite sides, dark floor, navy background. Workbench was agreed by the Director in
         the H04 order: "Produce an inexpensive Workbench or similarly low-cost blocking preview."
look=id  Cycles CPU, flat emission ID pass for word_legibility.py: each letter's FRONT (front cap + front rim bevel)
         red = 40*(i+1), BACK green = 40*(i+1), every other face (sides, tops, inner walls) BLUE = 40*(i+1); floor and
         sky black. Raw view transform, 1 sample, box filter: exact codes.

Both looks use the authoritative C2 master geometry (read in place, sha256 checked by hero_scene), no lights, no
haze. Also writes track.json (bl.export_track: Camera + letters), camera_log.json (BVH clearance to the letter meshes,
inside-solid test, speed, acceleration, turn rate) and letters_world.json (front outlines + ID codes).
"""
import argparse
import json
import math
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
import hero_scene as HS  # noqa: E402
from hero_scene import H, WORD, WORD_SHA  # noqa: E402

import bpy  # noqa: E402
import mathutils  # noqa: E402
from mathutils import Vector  # noqa: E402
from starframe import bl  # noqa: E402

P1, P2 = HS.P1, HS.P2
NAMES = ["T", "I", "P", "S", "Y"]
SRGB = lambda c: tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)  # noqa: E731


def args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--look", default="wb", choices=["wb", "id"])
    ap.add_argument("--res", default="640x360")
    ap.add_argument("--every", type=int, default=1)
    ap.add_argument("--blend", default="")
    a = ap.parse_args(argv)
    a.res = tuple(int(v) for v in a.res.split("x"))
    return a


def wb_materials(letters):
    cols = {"side": (0.075, 0.08, 0.09), "front": (0.93, 0.90, 0.84), "back": (0.075, 0.08, 0.09),
            "bevel": (0.86, 0.68, 0.36)}
    mats = []
    for k in ("front", "side", "back", "bevel"):
        m = bpy.data.materials.new("WB_" + k)
        m.diffuse_color = (*SRGB(cols[k]), 1.0)
        m.roughness = 0.5
        m.metallic = 0.0
        mats.append(m)
    HS.assign_letters(letters, mats)       # (front, side, back, bevel) -> classify_faces slots


def id_materials(letters, floor, front_zone=0.65):
    black = bl.emission("ID_black", (0, 0, 0), 0.0)
    for i, o in enumerate(letters):
        v = 40 * (i + 1) / 255.0
        fr = bl.emission(f"ID_front_{i}", (v, 0, 0), 1.0)
        bk = bl.emission(f"ID_back_{i}", (0, v, 0), 1.0)
        sd = bl.emission(f"ID_side_{i}", (0, 0, v), 1.0)
        me = o.data
        me.materials.clear()
        for m in (sd, fr, bk):
            me.materials.append(m)
        mw = o.matrix_world
        rot = mw.to_3x3()
        for p in me.polygons:
            n = (rot @ p.normal).normalized()
            c = mw @ p.center
            p.material_index = 1 if (n.y < -0.1 and c.y < front_zone) else (2 if n.y > 0.995 else 0)
    bl.assign(floor, black)


def camera_log(cam, letters, frames, out_dir):
    from mathutils.bvhtree import BVHTree
    dg = bpy.context.evaluated_depsgraph_get()
    trees = []
    for o in letters:
        e = o.evaluated_get(dg)
        me = e.to_mesh()
        verts = [o.matrix_world @ v.co for v in me.vertices]
        trees.append(BVHTree.FromPolygons(verts, [tuple(p.vertices) for p in me.polygons]))
        e.to_mesh_clear()
    sc = bpy.context.scene
    rows = []
    for f in frames:
        sc.frame_set(f)
        mw = cam.matrix_world
        loc = mw.translation.copy()
        fwd = -(mw.to_3x3() @ Vector((0, 0, 1)))
        dists, inside = [], False
        for tr in trees:
            hit = tr.find_nearest(loc)
            dists.append(hit[3] if hit[0] is not None else 1e9)
            n_hit, o_ = 0, loc.copy()
            for _ in range(64):
                h = tr.ray_cast(o_, Vector((1.0, 0.000123, 0.000071)))
                if h[0] is None:
                    break
                n_hit += 1
                o_ = h[0] + Vector((1e-4, 0, 0))
            inside = inside or (n_hit % 2 == 1)
        k = min(range(len(dists)), key=lambda j: dists[j])
        rows.append({"frame": f, "t": round((f - 1) / sc.render.fps, 4), "x": loc.x, "y": loc.y, "z": loc.z,
                     "heading_deg": math.degrees(math.atan2(fwd.y, fwd.x)),
                     "pitch_deg": math.degrees(math.asin(max(-1, min(1, fwd.z)))),
                     "lens_mm": cam.data.lens, "shift_y": cam.data.shift_y, "nearest_letter": NAMES[k],
                     "clearance_m": -dists[k] if inside else dists[k], "inside_solid": inside,
                     "fwd": [fwd.x, fwd.y, fwd.z]})
    import numpy as np
    fps = sc.render.fps
    P = np.array([[r["x"], r["y"], r["z"]] for r in rows])
    Fw = np.array([r["fwd"] for r in rows])
    v = np.gradient(P, axis=0) * fps
    a = np.gradient(v, axis=0) * fps
    ang = np.degrees(np.arccos(np.clip((Fw[1:] * Fw[:-1]).sum(1), -1, 1))) * fps
    ang = np.concatenate([[ang[0]], ang])
    for r, vi, ai, wi in zip(rows, v, a, ang):
        r["speed_mps"] = float(np.linalg.norm(vi))
        r["accel_mps2"] = float(np.linalg.norm(ai))
        r["turn_rate_dps"] = float(wi)
        del r["fwd"]
    with open(os.path.join(out_dir, "camera_log.json"), "w") as fh:
        json.dump({"cap_height_m": H, "fps": fps, "frames": rows}, fh, indent=0)
    return rows


def main():
    a = args()
    plan = json.load(open(a.plan))
    rows = plan["frames"]
    n = len(rows)
    os.makedirs(a.out, exist_ok=True)
    sc = bl.reset(fps=plan["fps"], frame_start=1, frame_end=n)
    data = P1.load_letters(str(WORD), H)
    letters = P2.build_letters(data, H, 0.5, 0.03, mode="plan")
    bpy.context.view_layer.update()
    floor = bl.plane("Floor", size=8000)
    if a.look == "wb":
        wb_materials(letters)
        fm = bpy.data.materials.new("WB_floor")
        fm.diffuse_color = (*SRGB((0.10, 0.105, 0.13)), 1.0)
        bl.assign(floor, fm)
    else:
        id_materials(letters, floor)
    bl.world(color=(0, 0, 0), strength=0.0)
    cam = bl.add_camera("Camera", lens=plan["lens_mm"], location=(0, -80, 5), target=(0, 0, 10))
    cam.data.clip_start, cam.data.clip_end = 0.05, 9000
    cam.data.sensor_width = 36.0
    prev = [None]
    by_f = {r["f"]: r for r in rows}

    def at(f):
        r = by_f[f]
        q = Vector(r["dir"]).to_track_quat("-Z", "Y")
        if prev[0] is not None and q.dot(prev[0]) < 0:
            q = -q
        prev[0] = q
        return {"loc": tuple(r["loc"]), "rot": q, "lens": float(r["lens"])}
    frames = [r["f"] for r in rows]
    bl.bake(cam, frames, at)
    for f in frames:
        cam.data.shift_y = by_f[f]["shift_y"]
        cam.data.keyframe_insert("shift_y", frame=f)
    for fc in cam.data.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
    sc.camera = cam
    if a.look == "wb":
        settings = bl.set_stage("blocking_wb", sc, res=a.res)
        sh = sc.display.shading
        sh.color_type = "MATERIAL"            # value-coded material colours instead of single clay
        sh.show_shadows = True
        sh.shadow_intensity = 0.55
        sh.show_cavity = False
        sh.show_specular_highlight = True
        sc.display.light_direction = (-0.45, -0.55, 0.70)   # from front-left above (lighting is NOT a study here)
        sh.background_type = "WORLD"
        sc.world.color = SRGB((0.045, 0.060, 0.105))
        sc.view_settings.view_transform = "Standard"
        sc.view_settings.look = "None"
        settings["note"] = "Workbench: value-coded colours, studio light + cast shadows; not the lit look"
    else:
        settings = bl.set_stage("blocking", sc, res=a.res)
        bpy.context.view_layer.material_override = None
        c = sc.cycles
        c.samples = 1
        c.use_adaptive_sampling = False
        c.use_denoising = False
        c.pixel_filter_type = "BOX"
        c.filter_width = 1.0
        c.max_bounces = 0
        sc.view_settings.view_transform = "Raw"
        sc.view_settings.look = "None"
        sc.render.use_motion_blur = False
        settings.update(samples=1, note="ID pass: emission codes, Raw, 1 sample, box filter")
    bpy.context.view_layer.update()
    log = camera_log(cam, letters, frames, a.out)
    outlines = {nm: [[[x, 0.0, y] for x, y in p] for p in g["polys"]] for nm, g in zip(NAMES, data["glyphs"])}
    with open(os.path.join(a.out, "letters_world.json"), "w") as fh:
        json.dump({"names": NAMES, "cap_height_m": H, "depth_m": 0.5 * H, "bevel_m": 0.03 * H, "front_plane_y": 0.0,
                   "outlines": outlines, "id_codes": {nm: 40 * (i + 1) for i, nm in enumerate(NAMES)},
                   "source": str(WORD), "sha256": WORD_SHA}, fh)
    bl.export_track(os.path.join(a.out, "track.json"), ["Camera"] + NAMES, frames=frames, scene=sc,
                    extra={"marks": plan["marks"], "route": plan["name"], "description": plan["description"],
                           "min_clearance_m": min(r["clearance_m"] for r in log), "look": a.look,
                           "settings": settings})
    with open(os.path.join(a.out, "plan.json"), "w") as fh:
        json.dump({"route": plan["name"], "look": a.look, "res": list(a.res), "settings": settings,
                   "geometry": {"path": str(WORD), "sha256": WORD_SHA}}, fh, indent=1, default=str)
    if a.blend:
        bl.save(a.blend)
    bl.render_frames(a.out, frames=frames[::a.every], scene=sc, prefix="f", settings=settings)


if __name__ == "__main__":
    main()
