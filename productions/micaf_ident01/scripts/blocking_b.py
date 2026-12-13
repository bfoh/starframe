"""MICAF STUDIOS ident 01, Direction B "The gradient opens": fuller storyboard + blocking motion test (15 s, 360 f).

The Director, 4 Dec 2026, after the C board and the C motion test: "do same for the B concept" (B: "the flat M, then a
push into the band where red turns orange. It is the closest to the Netflix sting, so it is the most likely to read as
a copy").

    cd productions/micaf_ident01
    nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python scripts/blocking_b.py -- \
        --out stages/blocking/B_v01 [--every 12 | --frames 1,96 | --range 90-110] [--no-render]
    nice -n 19 blender36 ... --python scripts/blocking_b.py -- --out stages/blocking/B_v01 --panels storyboard/panels_b_full

One timeline drives both: the 12 board panels are stills of the motion test (960x400, 64 samples, like the C board),
so the board and the test cannot disagree.

- Scene: storyboard/scripts/sb_build.py (the traced logo, TRACE-IOU 0.9988), the pieces flat (thick 1 = 0.06 m),
  pure emission on black, the B "sheets" field behind the mark (176 translucent quads at 45 deg in the gradient's own
  hues, y 0.12-8 m), no lights.
- Beats (all PROPOSALS):
  1. the flat M arrives piece by piece (Red, Bridge up its seams' bisector, Orange; 2-4 frames apart in their starts);
  2. readable flat M; the push starts at 1.2 s on the point P where red turns orange (ramp 0.58, on the Bridge),
     exponential (scale = exp(0.231 (t-1.2)^3)), fixed orientation so P is the focus of expansion;
  3. the face dissolves (Principled alpha) into the sheets as the band fills the frame; the camera passes the plane;
  4. through the sheets towards a small window of the band (a 0.8 m plate carrying the brand gradient by world x, at
     y = 6 m), which fills the frame: the hidden join (6.6 s, at 10 cm, identical picture on both sides);
  5. the camera is in front of P again and pulls back (log distance, ease-out cubic; lens 30 -> 135)
     to the frontal lock-up; the cuts stay dark (B's design); type, hold, exit to black.
- Stage: blocking (Cycles CPU, 4 samples + OIDN), 432x180 (2.40:1); transparent bounces 32 for the stacked sheets.
"""
import json
import math
import pathlib
import sys
import time

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import blocking_c as BC  # noqa: E402  (pchip, offsets geometry, the sb_build import)
SB = BC.SB
from starframe import bl  # noqa: E402
from starframe import easing as E  # noqa: E402

PROD = BC.PROD
FPS, N = 24, 360
W, H = 432, 180
THICK = 1.0
ZM = SB.ZMARK
XP = SB.XMIN + 0.58 * (SB.XMAX - SB.XMIN)          # where red turns orange (ramp 0.58), on the Bridge
P = Vector((XP, 0.0, ZM))
LENS0 = 30.0
FW0 = (SB.px(0, SB.T_)[1] - SB.px(0, SB.B_)[1]) / 0.38 * 2.4   # the mark at 38 % of the picture height (as LKM)
D0 = FW0 * LENS0 / 36.0
T_PUSH, A_PUSH = 1.2, 0.231                           # scale = exp(A (t - T_PUSH)^3): +4 %/s at 1.45 s, x2.6 at 2.65 s
D_HIDE = 0.0075                                       # the face is hidden once the camera is this close (clip 5 mm)
T_CROSS = T_PUSH + (math.log(D0 / D_HIDE) / A_PUSH) ** (1 / 3)
Y_T, T_SIZE = 6.0, 0.80   # the window of the band at the end of the sheets (v01 render 1: 0.3 m left ~4 frames of
                          # black between the last sheets at f151-154 before it covered the frame; 0.8 m covers it by
                          # f151, while 0.6 m of sheets are still in front)
T_JOIN = 6.6                                          # the first pull-back frame is the first frame after this
D_JOIN = 0.10    # v01 proof: 1.2 cm gave ~2 s of flat colour; the window carries the band's own gradient, so 10 cm
                 # (12 cm of picture, no edge in it) matches on both sides of the join
T_LAND = 10.4
LK = SB.LK


def t_of(f):
    return f / FPS


def ramp_lin(u):
    """The brand ramp (sb_build.RAMP) in linear RGB at position u, as the ColorRamp node interpolates it."""
    stops = SB.RAMP
    for (ua, ca), (ub, cb) in zip(stops, stops[1:]):
        if ua <= u <= ub:
            k = 0.0 if ub == ua else (u - ua) / (ub - ua)
            return Vector(SB.srgb2lin(ca)).lerp(Vector(SB.srgb2lin(cb)), k)
    return Vector(SB.srgb2lin(stops[-1][1]))


P_COL = ramp_lin(0.58)

# ------------------------------------------------------------------ the pieces arrive (flat, emissive)
ARRIVE = {  # piece: (start s, end s, direction it comes FROM (2D x,z), distance m)
    "RedPillar": (0.08, 0.50, Vector((-1.0, 0.0)), 0.08),
    "Bridge": (0.25, 0.70, -BC.BIS, 0.08),
    "OrangePillar": (0.42, 0.88, Vector((1.0, 0.0)), 0.08),
}


def arrive(k, t):
    t0, t1, d, dist = ARRIVE[k]
    u = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
    off = d * dist * (1.0 - E.ease_out_cubic(u))
    level = E.smoothstep(min(1.0, u / 0.6)) if t >= t0 else 0.0
    return (off.x, off.y), level


FACE_EXIT = BC.pchip([(14.2, 1.0), (14.75, 0.0)])                    # display level of the faces at the exit
# the type starts as the camera visibly lands (the ease-out cubic is below one pixel per frame from ~10.0 s) and takes
# 1.5 s (cinematic-ident T-EDIT-01, Summit); v01 render 2 started it at 10.6 s and media_inspect measured the lock-up
# still for 0.9 s (10.04-10.92 s) before the name showed
TYPE = BC.pchip([(10.0, 0.0), (11.5, 1.0), (14.2, 1.0), (14.6, 0.0)])  # display level of the type


def face_alpha(t):
    if T_CROSS - 0.35 <= t < T_JOIN:
        return 1.0 - E.smoothstep((t - (T_CROSS - 0.35)) / 0.35)
    return 1.0


# ------------------------------------------------------------------ camera
def camera(t):
    """-> (phase, loc, lens). The camera always looks along +Y (frontal, no rotation)."""
    if t < T_PUSH:
        return "readable", Vector((P.x, -D0, P.z)), LENS0
    if t < T_CROSS:
        d = D0 * math.exp(-A_PUSH * (t - T_PUSH) ** 3)
        return "push", Vector((P.x, -d, P.z)), LENS0
    if t <= T_JOIN:
        u = (t - T_CROSS) / (T_JOIN - T_CROSS)
        e = 0.15 * u + 0.85 * u ** 5                                  # rushes towards the warm light
        dist = math.exp(math.log(Y_T + D_HIDE) + (math.log(D_JOIN) - math.log(Y_T + D_HIDE)) * e)
        return "sheets", Vector((P.x, Y_T - dist, P.z)), LENS0
    if t < T_LAND:
        u = (t - T_JOIN) / (T_LAND - T_JOIN)
        # ease-out cubic on log distance: leaves the band at once (a sine start held the colour ~1.3 s in the v01 proof)
        # and lands with zero speed (v01 render: an exponent of 1.6 still moved 0.077 m/frame one frame before the stop,
        # camera_qc CAM-STEP-JUMP f249)
        e = 1.0 - (1.0 - u) ** 3
        dist = math.exp(math.log(D_JOIN) + (math.log(-LK["loc"][1]) - math.log(D_JOIN)) * e)
        lens = math.exp(math.log(LENS0) + (math.log(LK["lens"]) - math.log(LENS0)) * e)
        xz = Vector((P.x, P.z)).lerp(Vector((LK["loc"][0], LK["loc"][2])), e)
        return "pullback", Vector((xz.x, -dist, xz.y)), lens
    return "lockup", Vector(LK["loc"]), LK["lens"]


PANELS = [  # the fuller board: stills of this timeline (t in s; f = round(t * 24))
    dict(id="B01", t=0.40, was="B1", beat="The flat M arrives piece by piece: the red pillar, then the Bridge slides up beside it",
         cam_note="Camera: locked, frontal, the mark at 38 % of the picture height"),
    dict(id="B02", t=1.00, was="B2", beat="Readable flat M on black; the cuts stay dark",
         cam_note="Camera: locked; the push is about to start"),
    dict(id="B03", t=1.90, beat="The push begins, slow, on the band where red turns orange",
         cam_note="Camera: frontal dolly on the line to that point (focus of expansion), 30 mm"),
    dict(id="B04", t=2.80, beat="The push accelerates; the M's edges leave the frame",
         cam_note="Camera: exponential push (scale x2.6)"),
    dict(id="B05", t=3.40, was="B3", beat="The band fills the frame: red turning orange",
         cam_note="Camera: 6 cm from the face"),
    dict(id="B06", t=4.10, was="B4", beat="The face dissolves: the gradient opens into translucent sheets at 45°",
         cam_note="Camera: through the surface"),
    dict(id="B07", t=5.20, beat="Inside the gradient: broad warm sheets drift past; far ahead, a faint square window of the band",
         cam_note="Camera: travelling on, slow"),
    dict(id="B08", t=6.10, was="B5", beat="The camera rushes on; the sheets thin and the window swells",
         cam_note="Camera: accelerating into the window"),
    dict(id="B09", t=6.55, beat="The join: the frame is the band again, red turning orange",
         cam_note="Camera: hidden cut; the picture is the same on both sides"),
    dict(id="B10", t=7.80, beat="Pulling back out of the band: the gradient, then the cut edges, then the M",
         cam_note="Camera: frontal pull-back, distance eased in log; lens 30 to 135 mm"),
    dict(id="B11", t=10.40, beat="The camera has landed: flat lock-up on black, the cuts simply dark; the name begins",
         cam_note="Camera: locked frontal (brand-exact)"),
    dict(id="B12", t=12.80, was="B6", beat="MICAF STUDIOS under the mark; hold, then out to black",
         cam_note="Camera: locked"),
]


# ------------------------------------------------------------------ build + keys
def build():
    S = SB.build()
    SB.apply(S, dict(objs="pieces", thick=THICK, ground=False, world="#000000", sheets="B", sheet_keep=999,
                     face_emit=1.0, albedo=0.0, cam=dict(loc=(0, -3, 0), tgt=(0, 0, 0), lens=30)))
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, N
    # one brand material per piece, so each can fade in on its own clock
    for k, o in S["pieces"].items():
        m = S["mat_mark"].copy()
        m.name = f"M_Brand_{k}"
        o.data.materials.clear()
        o.data.materials.append(m)
    # the window of the band at the end of the sheets: the brand material itself, object at x = z = 0 so its object
    # coordinates are world x (the ramp maps x), the plate around P: the join shows the same picture on both sides
    h = T_SIZE / 2
    me = bpy.data.meshes.new("BandWindow")
    me.from_pydata([(P.x - h, 0, P.z - h), (P.x + h, 0, P.z - h), (P.x + h, 0, P.z + h), (P.x - h, 0, P.z + h)],
                   [], [(0, 1, 2, 3)])
    S["term"] = bl.link(bpy.data.objects.new("BandWindow", me))
    S["term"].location = (0, Y_T, 0)
    tm = S["mat_mark"].copy()
    tm.name = "M_BandWindow"
    SB.set_brand(tm, 1.0, 0.0)
    tm.node_tree.nodes["bsdf"].inputs["Alpha"].default_value = 1.0
    bl.assign(S["term"], tm)
    return S


def key_all(S):
    sc = bpy.context.scene
    cam = S["cam"]
    cam.rotation_mode = "QUATERNION"
    q = Vector((0, 1, 0)).to_track_quat("-Z", "Y")
    pm = {k: o.active_material.node_tree.nodes["bsdf"] for k, o in S["pieces"].items()}
    tb = [m.node_tree.nodes["bsdf"] for m in (S["mat_micaf"], S["mat_studios"])]
    log = []
    for f in range(1, N + 1):
        t = t_of(f)
        phase, loc, lens = camera(t)
        cam.location = loc
        cam.rotation_quaternion = q
        cam.data.lens = lens
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_quaternion", frame=f)
        cam.data.keyframe_insert("lens", frame=f)
        alpha = face_alpha(t)
        hide_faces = phase == "sheets" and loc.y > -D_HIDE
        exit_l = FACE_EXIT(t)
        levels = {}
        for k, o in S["pieces"].items():
            (ox, oz), lv = arrive(k, t)
            o.location = (ox, SB.DEPTH / 2 * THICK, oz)
            o.keyframe_insert("location", frame=f)
            levels[k] = lv * exit_l
            pm[k].inputs["Emission Strength"].default_value = levels[k] ** 2.2
            pm[k].inputs["Alpha"].default_value = alpha
            pm[k].inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
            pm[k].inputs["Alpha"].keyframe_insert("default_value", frame=f)
            o.hide_render = hide_faces
            o.keyframe_insert("hide_render", frame=f)
        sheets_on = T_CROSS - 0.35 <= t <= T_JOIN
        for o in S["sheet_objs"]:
            o.hide_render = not sheets_on
            o.keyframe_insert("hide_render", frame=f)
        S["term"].hide_render = not (T_CROSS - 0.35 <= t <= T_JOIN)
        S["term"].keyframe_insert("hide_render", frame=f)
        tl = TYPE(t)
        for b in tb:
            b.inputs["Emission Strength"].default_value = tl ** 2.2
            b.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
        for o in S["type"]:
            o.hide_render = tl <= 1e-4
            o.keyframe_insert("hide_render", frame=f)
        fw = (-loc.y if phase != "sheets" else Y_T - loc.y) * 36.0 / lens
        log.append({"f": f, "t": round(t, 4), "phase": phase, "cam_y": round(loc.y, 5), "lens": round(lens, 2),
                    "frame_width_m": round(fw, 4), "face_alpha": round(alpha, 3), "faces_hidden": hide_faces,
                    "levels": {k: round(v, 3) for k, v in levels.items()}, "sheets": sheets_on, "type": round(tl, 3)})
    for a in bpy.data.actions:
        for fc in a.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"
    return log


def stage(sc, res, samples=None):
    settings = bl.set_stage("blocking", res=res, samples=samples)
    bpy.context.view_layer.material_override = None
    settings["clay"] = False
    settings["note"] = "clay removed: B is the brand gradient itself; Standard view + Fog Glow (sb_build)"
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    sc.cycles.transparent_max_bounces = 32
    settings["transparent_max_bounces"] = 32
    return settings


def render_panels(S, out, only=None):
    sc = bpy.context.scene
    out.mkdir(parents=True, exist_ok=True)
    stage(sc, (960, 400), 64)
    next(n for n in sc.node_tree.nodes if n.type == "GLARE").size = 9   # 960 px (lesson 2026-12-04, as the C board)
    rec = {"res": [960, 400], "samples": 64, "glare_size": 9, "blender": bpy.app.version_string, "panels": []}
    only = set(only or [])
    for P_ in PANELS:
        if only and P_["id"] not in only:
            continue
        f = round(P_["t"] * FPS)
        sc.frame_set(f)
        bpy.context.view_layer.update()
        cam = sc.camera
        arrows = []
        for k, o in S["pieces"].items():
            (ox, oz), lv = arrive(k, t_of(f))
            if abs(ox) + abs(oz) > 1e-6 and not o.hide_render and lv > 0.05:   # only pieces already lit
                c = o.matrix_world @ (sum((Vector(b) for b in o.bound_box), Vector()) / 8)
                h = c - Vector((ox, 0, oz))
                pr = [world_to_camera_view(sc, cam, v) for v in (c, h)]
                arrows.append({"piece": k, "from": [round(pr[0].x * 960, 1), round((1 - pr[0].y) * 400, 1)],
                               "to": [round(pr[1].x * 960, 1), round((1 - pr[1].y) * 400, 1)]})
        bl.guard_resolution(sc)
        sc.render.filepath = str(out / f"{P_['id']}.png")
        t0 = time.time()
        bpy.ops.render.render(write_still=True)
        dt = round(time.time() - t0, 2)
        print("SF_PANEL", P_["id"], dt, flush=True)
        rec["panels"].append({"id": P_["id"], "t": f"{P_['t']:.2f} s", "f": f"f{f}", "beat": P_["beat"],
                              "cam_note": P_["cam_note"], "new": "was" not in P_, "was": P_.get("was"),
                              "seconds": dt, "arrows": arrows})
    if only and (out / "panels.json").exists():   # re-rendered panels replace their entries; the rest are kept
        old = json.loads((out / "panels.json").read_text())
        new = {p["id"]: p for p in rec["panels"]}
        old["panels"] = [new.get(p["id"], p) for p in old["panels"]]
        rec = old
    (out / "panels.json").write_text(json.dumps(rec, indent=1))


def main():
    a = bl.args_after_dashes()
    arg = lambda k: a[a.index(k) + 1]  # noqa: E731
    out = (PROD / arg("--out")).resolve()
    out.mkdir(parents=True, exist_ok=True)
    S = build()
    sc = bpy.context.scene
    settings = stage(sc, (W, H), int(arg("--samples")) if "--samples" in a else None)
    log = key_all(S)
    (out / "blocking_log.json").write_text(json.dumps({
        "director": "do same for the B concept (4 Dec 2026)", "fps": FPS, "frames": N, "res": [W, H],
        "P": list(P), "P_colour_linear": list(P_COL), "D0": D0, "t_cross": T_CROSS, "t_join": T_JOIN,
        "t_land": T_LAND, "settings": settings, "frames_log": log}, indent=1))
    bl.save(str(out / "blocking_b.blend"))
    if "--panels" in a:
        render_panels(S, (PROD / arg("--panels")).resolve(), arg("--only").split(",") if "--only" in a else None)
        return
    trk = out / "tracks"
    phases = [("readable+push", 1, math.floor(T_CROSS * FPS)), ("sheets", math.floor(T_CROSS * FPS) + 1,
              math.floor(T_JOIN * FPS)), ("pullback+lockup", math.floor(T_JOIN * FPS) + 1, N)]
    for name, f0, f1 in phases:
        bl.export_track(str(trk / f"cam_{name}.json"), ["Cam", "Bridge"], frames=range(f0, f1 + 1))
    if "--no-render" in a:
        return
    if "--range" in a:
        lo, hi = (int(x) for x in arg("--range").split("-"))
        frames, sub = list(range(lo, hi + 1)), "frames"
    elif "--frames" in a:
        frames, sub = [int(x) for x in arg("--frames").split(",")], "proof"
    elif "--every" in a:
        frames, sub = sorted(set(list(range(1, N + 1, int(arg("--every")))) + [N])), "proof"
    else:
        frames, sub = list(range(1, N + 1)), "frames"
    t0 = time.time()
    r = bl.render_frames(str(out / sub), frames=frames, settings=settings)
    print("SF_DONE", len(r["frames"]), "frames", round(time.time() - t0, 1), "s; median", r.get("median_s_per_frame"),
          flush=True)


if __name__ == "__main__":
    main()
