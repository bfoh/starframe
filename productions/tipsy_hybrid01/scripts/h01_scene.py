"""OFFICIAL TIPSY TV, Hybrid Pilot 01 (Test A): Blender-only camera and lighting proof, 5.0 s / 120 frames.

One sculptural shot. The five upright TIPSY letters (C2 PRESTIGE WIDE REFINED, read in place from
productions/tipsy_proof02/brand/candidates/, built by Proof 02's own letter builder) stand as monumental
sculptures on a dark polished plaza at blue hour. Only the camera moves: from a low close three-quarter view on
the T it arcs and rises to the frontal lock-up, then holds. The letters never move and are never replaced.

    blender36 -b --factory-startup --python-exit-code 1 --python h01_scene.py -- \
        --out DIR --look lit|id [--stage motion|lookdev|blocking] [--res 1280x720] [--samples N] \
        [--frames all|1,72,120|1-120:2|none] [--blend PATH] [--track PATH] [--opt key=value ...]

look=lit  beauty pass: warm-white satin fronts, graphite-metal sides, champagne-gold bevels; sun key from
          front-left, red rim from back-left and gold rim from back-right (brand swatches), navy sky
look=id   flat emission classes for masks (no blur, Standard view): letter fronts incl. the front rim bevel
          R = 40*(i+1) (T..Y = 40..200), other letter faces G = 40*(i+1), floor B = 128, sky black;
          plus a 16-bit depth PNG per frame in DIR/depth/ (linear map, near/far in DIR/plan.json)
look=alpha soft coverage WITH the beauty's motion blur and pixel filter: R = letter fronts (identity), G = other letter
          faces, floor and sky black. R is the identity alpha and R+G the letters alpha, matching the blurred
          beauty edge for edge (added 22 Nov 2026: sharp ID masks lose the beauty's motion-blur trails in a composite)
Units: metres. Cap height H 20 m, letter depth 0.5 H, bevel 0.03 H (Proof 02/04 values). Front faces on y = 0.
"""
import argparse
import json
import math
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve()
ROOT = next(p for p in HERE.parents if (p / "lib" / "starframe").is_dir())
sys.path.insert(0, str(ROOT / "lib"))
for s in ("studio-identity-typography", "3d-modeling-materials", "cinematic-lighting-vfx", "cinematography"):
    sys.path.insert(0, str(ROOT / ".claude" / "skills" / s / "scripts"))
sys.path.insert(0, str(ROOT / "productions" / "tipsy_pilot001" / "scripts"))
sys.path.insert(0, str(ROOT / "productions" / "tipsy_proof02" / "scripts"))

import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402
from starframe import bl  # noqa: E402
from starframe import easing as E  # noqa: E402
import proof01_scene as P1  # noqa: E402  (load_letters, _sun)
import p02_scene as P2  # noqa: E402  (build_letters, classify_faces: the C2 letter builder)

FPS, N = 24, 120
WORD = ROOT / "productions/tipsy_proof02/brand/candidates/C2_PRESTIGE_WIDE_REFINED/word_3d.json"
WORD_SHA = "aae8658bd320bd433cfa626d21bb33781cb1d7f7da19b3ca98498580a46b39f9"
NAMES = ["T", "I", "P", "S", "Y"]
NEAR, FAR = 5.0, 600.0          # depth PNG mapping (metres)


def srgb(c):
    return tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in c)


def parse():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--look", default="lit", choices=["lit", "id", "alpha"])
    ap.add_argument("--stage", default="motion")
    ap.add_argument("--res", default="1280x720")
    ap.add_argument("--samples", type=int, default=None)
    ap.add_argument("--frames", default="all")
    ap.add_argument("--blend", default=None)
    ap.add_argument("--track", default=None)
    ap.add_argument("--opt", action="append", default=[])
    a = ap.parse_args(bl.args_after_dashes())
    a.opt = dict(kv.split("=", 1) for kv in a.opt)
    a.res = tuple(int(v) for v in a.res.lower().split("x"))
    return a


def frame_list(spec):
    if spec == "none":
        return []
    if spec == "all":
        return list(range(1, N + 1))
    out = []
    for part in spec.split(","):
        step = 1
        if ":" in part:
            part, step = part.split(":")
            step = int(step)
        if "-" in part:
            a, b = (int(v) for v in part.split("-"))
            out += list(range(a, b + 1, step))
        else:
            out.append(int(part))
    return out


def bezier(p0, p1, p2, p3, s):
    p0, p1, p2, p3 = (Vector(p) for p in (p0, p1, p2, p3))
    u = 1 - s
    return u ** 3 * p0 + 3 * u * u * s * p1 + 3 * u * s * s * p2 + s ** 3 * p3


# ------------------------------------------------------------------ camera (DESIGN values; see plan.json)
P0, P1c, P2c, P3 = (-52.0, -16.0, 2.0), (-52.0, -50.0, 3.0), (-22.0, -120.0, 8.0), (0.0, -135.0, 10.0)
T0, T1 = Vector((-36.0, 0.0, 13.0)), Vector((0.0, 0.0, 10.0))
# v2 (22 Nov 2026, MEASURED on probe v1): the C2 word is ~90 m wide at H 20 m, so the v1 end at 88 m filled 93 % of
# the width; 135 m gives ~64 %. v1 opened on a readable "TIPS"; v2 opens on the T alone, low and close.
MOVE_END = 100                  # min-jerk travel frames 1..100, locked hold 101..120


def progress(f):
    return E.min_jerk((f - 1) / (MOVE_END - 1)) if f < MOVE_END else 1.0


def bake_camera(cam, frames):
    cam.rotation_mode = "QUATERNION"
    prev = None
    for f in frames:
        s = progress(f)
        loc = bezier(P0, P1c, P2c, P3, s)
        tgt = T0.lerp(T1, s)
        q = (tgt - loc).to_track_quat("-Z", "Y")
        if prev is not None and prev.dot(q) < 0:
            q.negate()
        prev = q
        cam.location = loc
        cam.rotation_quaternion = q
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_quaternion", frame=f)
    for fc in cam.animation_data.action.fcurves:
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"


# ------------------------------------------------------------------ looks
def look_lit(letters, floor, o):
    front = bl.principled("Front_white", base=srgb((0.969, 0.965, 0.949)), roughness=float(o.get("front_rough", 0.34)))
    side = bl.principled("Side_graphite", base=srgb((0.11, 0.115, 0.14)), metallic=0.7, roughness=0.32)
    bevel = bl.principled("Bevel_gold", base=srgb((0.906, 0.686, 0.333)), metallic=1.0, roughness=0.22)
    for L in letters:
        me = L.data
        me.materials.clear()
        for m in (side, front, side, bevel):       # classify_faces slots: 0 side, 1 front, 2 back, 3 bevel
            me.materials.append(m)
        P2.classify_faces(L)
    bl.assign(floor, bl.principled("Plaza", base=srgb((0.035, 0.040, 0.060)), roughness=float(o.get("floor_rough", 0.22))))
    bl.world(color=srgb((0.03, 0.045, 0.10)), strength=float(o.get("sky", 1.0)),
             horizon=srgb((0.105, 0.095, 0.165)), zenith=srgb((0.010, 0.018, 0.055)))
    P1._sun("Key", float(o.get("key", 3.2)), float(o.get("key_az", -38)), float(o.get("key_el", 34)), (1.0, 0.95, 0.88), angle=1.5)
    P1._sun("Rim_red", float(o.get("red", 4.0)), -145.0, 18.0, (1.0, 0.07, 0.10), angle=2.0)
    P1._sun("Rim_gold", float(o.get("gold", 4.0)), 145.0, 18.0, (1.0, 0.62, 0.22), angle=2.0)
    # v1 had an emissive horizon-glow plane: it read as a flat orange wall and turned the floor gold (OBSERVED,
    # probe v1). Removed; the warm note now lives only in the gold rim and bevels.
    sc = bpy.context.scene
    sc.view_settings.view_transform = "Filmic"
    sc.view_settings.look = "Medium High Contrast"
    return {"look": "lit", "view_transform": "Filmic", "look_contrast": "Medium High Contrast"}


def look_id(letters, floor, front_zone, soft=False):
    black = bl.emission("ID_black", (0, 0, 0), 0.0)
    for i, L in enumerate(letters):
        v = 1.0 if soft else 40 * (i + 1) / 255.0
        fr = bl.emission(f"ID_front_{i}", (v, 0, 0), 1.0)
        ot = bl.emission(f"ID_other_{i}", (0, v, 0), 1.0)
        me = L.data
        me.materials.clear()
        me.materials.append(ot)
        me.materials.append(fr)
        rot = L.matrix_world.to_3x3()
        for p in me.polygons:
            n = (rot @ p.normal).normalized()
            c = L.matrix_world @ p.center
            p.material_index = 1 if (n.y < -0.1 and c.y < front_zone) else 0
    bl.assign(floor, bl.emission("ID_floor", (0, 0, 0 if soft else 128 / 255.0), 1.0))
    bl.world(color=(0, 0, 0), strength=0.0)
    sc = bpy.context.scene
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    if soft:
        sc.cycles.use_denoising = False
        return {"look": "alpha", "view_transform": "Standard", "motion_blur": "as the beauty", "R": "identity alpha", "G": "other letter faces"}
    sc.render.use_motion_blur = False
    sc.cycles.use_denoising = False
    sc.cycles.filter_width = 1.0
    sc.view_layers[0].use_pass_z = True
    sc.use_nodes = True
    nt = sc.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    rl = nt.nodes.new("CompositorNodeRLayers")
    comp = nt.nodes.new("CompositorNodeComposite")
    nt.links.new(rl.outputs["Image"], comp.inputs["Image"])
    mr = nt.nodes.new("CompositorNodeMapRange")
    mr.inputs[1].default_value, mr.inputs[2].default_value = NEAR, FAR
    mr.inputs[3].default_value, mr.inputs[4].default_value = 0.0, 1.0
    mr.use_clamp = True
    nt.links.new(rl.outputs["Depth"], mr.inputs[0])
    fo = nt.nodes.new("CompositorNodeOutputFile")
    fo.base_path = os.path.join(bpy.context.scene["sf_out"], "depth")
    fo.format.file_format = "PNG"
    fo.format.color_mode = "BW"
    fo.format.color_depth = "16"
    fo.file_slots[0].path = "d"
    nt.links.new(mr.outputs[0], fo.inputs[0])
    return {"look": "id", "view_transform": "Standard", "depth_png": {"near_m": NEAR, "far_m": FAR, "mapping": "linear, clamped"}}


def main():
    a = parse()
    o = a.opt
    os.makedirs(a.out, exist_ok=True)
    sc = bl.reset(fps=FPS, frame_start=1, frame_end=N)
    sc["sf_out"] = os.path.abspath(a.out)
    H, depth_h, bevel_h = float(o.get("H", 20.0)), 0.5, 0.03
    data = P1.load_letters(str(WORD), H)
    letters = P2.build_letters(data, H, depth_h, bevel_h, mode="plan")
    floor = bl.plane("Floor", size=4000, location=(0, 0, 0))
    info = look_lit(letters, floor, o) if a.look == "lit" else look_id(letters, floor, 1.05 * bevel_h * H + 0.02, soft=(a.look == "alpha"))
    cam = bl.add_camera("Cam", lens=float(o.get("lens", 35.0)), location=P0, target=tuple(T0))
    cam.data.clip_start, cam.data.clip_end = 0.5, 3000
    frames_all = list(range(1, N + 1))
    bake_camera(cam, frames_all)
    sc.camera = cam
    settings = bl.set_stage(a.stage, sc, res=a.res, samples=a.samples)
    if a.look == "alpha":
        sc.cycles.use_denoising = False
        sc.cycles.samples = a.samples or 32
    if a.look == "id":
        sc.render.use_motion_blur = False
        sc.cycles.use_denoising = False
        sc.cycles.samples = a.samples or 16
    xs = [L.matrix_world.translation.x for L in letters]
    plan = {
        "production": "tipsy_hybrid01", "shot": "H01 sculptural lock-up", "fps": FPS, "frames": [1, N],
        "duration_s": N / FPS, "res": list(a.res), "look": info,
        "identity_asset": {"path": str(WORD), "sha256": WORD_SHA, "class": "identity-critical",
                           "status": "upright proposal C2 (decision D-P3-2 open); approved brand reference is the italic concept PNG"},
        "letters": {"cap_height_m": H, "depth_m": depth_h * H, "bevel_m": bevel_h * H, "centres_x_m": [round(x, 3) for x in xs]},
        "camera": {"lens_mm": cam.data.lens, "sensor_mm": cam.data.sensor_width, "bezier": [P0, P1c, P2c, P3],
                   "target": [list(T0), list(T1)], "timing": f"min-jerk frames 1-{MOVE_END}, locked hold {MOVE_END + 1}-{N}",
                   "roll_deg": 0.0, "end_pitch_deg": 0.0},
        "beats": [[1, 24, "low and close on the T's edge: a monumental white slab, gold bevel, red rim on its side"],
                  [25, 84, "the camera arcs right and rises; the word assembles left to right in perspective"],
                  [85, 100, "settles frontal at mid-letter height: the front faces project as the exact wordmark"],
                  [101, 120, "locked hold on the lock-up"]],
        "settings": settings, "opts": o,
    }
    json.dump(plan, open(os.path.join(a.out, "plan.json"), "w"), indent=1, default=str)
    if a.track:
        bl.export_track(a.track, ["Cam"] + NAMES, frames_all, sc, extra={"plan": "see plan.json"})
    if a.blend:
        bl.save(a.blend)
    fr = frame_list(a.frames)
    if fr:
        log = bl.render_frames(a.out, fr, sc, settings=settings)
        print("SF_DONE", len(log["frames"]), "frames", log.get("total_seconds"), "s median", log.get("median_s_per_frame"))


if __name__ == "__main__":
    main()
