"""MICAF STUDIOS ident 01, Direction C "The Bridge slides home": blocking motion test (15 s, 360 f @ 24, 2.40:1).

The Director, 4 Dec 2026: "make a motion test of direction C" (after the fuller C storyboard, "Yes, fuller board").

    cd productions/micaf_ident01 && nice -n 19 blender36 -b --factory-startup --python-exit-code 1 \
        --python scripts/blocking_c.py -- --out stages/blocking/C_v01 [--every 12 | --frames 1,96,250 | --range 183-260] [--samples 4]
        [--no-render]

- Scene: storyboard/scripts/sb_build.py (the traced logo, TRACE-IOU 0.9988, cut into RedPillar / Bridge /
  OrangePillar; thick 4 = 0.24 m deep), the same world as the C storyboard panels.
- Timeline: the fuller C board (storyboard/panels_c_full, STORYBOARD.md "C, fuller board"). Six shots, then one
  continuous arc into the frontal lock-up; the cuts are the board's.
- Motion: everything is keyed on every frame (linear between frames), so the .blend scrubs and export_track reads the
  real motion. The pillars move sideways on the floor; the Bridge rises out of the floor UP the bisector of its two
  seams (55.9 deg). The board stills used 45 deg, which cuts 0.225*b into the Red pillar once the pillars are home
  (DERIVED from the trace); the bisector keeps 3 % of the remaining travel as clearance on both seams.
- Stage: "blocking" (Cycles CPU, 4 samples + OIDN), 432x180 so the board's 2.40:1 framing holds at the blocking
  height. The clay override is removed: Direction C is about the light in the closing gaps, as v14 kept its light.
"""
import json
import math
import pathlib
import sys
import time

import bpy
from mathutils import Vector

PROD = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROD / "storyboard" / "scripts"))
import sb_build as SB  # noqa: E402
from starframe import bl  # noqa: E402
from starframe import easing as E  # noqa: E402

FPS, N = 24, 360
W, H = 432, 180
ZB = SB.px(0, SB.B_)[1]
ZM = SB.ZMARK
THICK = 4.0


def t_of(f):
    return f / FPS          # the board's convention: f14 = 0.60 s, f96 = 4.00 s


# ------------------------------------------------------------------ geometry facts (2D: x, z)
def v2(p):
    return Vector(SB.px(*p))


D1 = (v2(SB.T1) - v2(SB.S1)).normalized()     # seam 1 (Red | Bridge), 54.2 deg
D2 = (v2(SB.S2) - v2(SB.T2)).normalized()     # seam 2 (Bridge | Orange), 57.6 deg
BIS = (D1 + D2).normalized()                  # the Bridge's travel: up the seams' bisector
POLY = {k: [Vector(p) for p in SB.m(v)] for k, v in SB.PIECES.items()}


# ------------------------------------------------------------------ curves
def pchip(keys):
    """Monotone cubic through (t, v) keys (Fritsch-Carlson), at rest at both ends: no overshoot between keys."""
    xs = [k[0] for k in keys]
    ys = [k[1] for k in keys]
    n = len(xs)
    h = [xs[i + 1] - xs[i] for i in range(n - 1)]
    dl = [(ys[i + 1] - ys[i]) / h[i] for i in range(n - 1)]
    m = [0.0] * n
    for i in range(1, n - 1):
        if dl[i - 1] * dl[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / dl[i - 1] + w2 / dl[i])

    def f(t):
        if t <= xs[0]:
            return ys[0]
        if t >= xs[-1]:
            return ys[-1]
        i = max(j for j in range(n - 1) if xs[j] <= t)
        u = (t - xs[i]) / h[i]
        return ((2 * u ** 3 - 3 * u ** 2 + 1) * ys[i] + (u ** 3 - 2 * u ** 2 + u) * h[i] * m[i]
                + (-2 * u ** 3 + 3 * u ** 2) * ys[i + 1] + (u ** 3 - u ** 2) * h[i] * m[i + 1])
    return f


def hexlin(h):
    return Vector(SB.srgb2lin(h))


def colour(keys):
    """Hex colour keys -> linear RGB, smoothstep between keys."""
    def f(t):
        if t <= keys[0][0]:
            return hexlin(keys[0][1])
        for (ta, ca), (tb, cb) in zip(keys, keys[1:]):
            if t <= tb:
                return hexlin(ca).lerp(hexlin(cb), E.smoothstep((t - ta) / (tb - ta)))
        return hexlin(keys[-1][1])
    return f


# Piece travel (metres still to go). Keys follow the board's states (C02 1.5 s ... C07 7.2 s) with a heavier start
# and a long brake, so the last centimetres (the hairline) take about a second. The Bridge leads, the pillars close
# on it, and the Bridge seats last (7.50 s, f180).
PILLAR = pchip([(2.0, 0.42), (2.6, 0.40), (4.0, 0.27), (5.2, 0.13), (6.5, 0.04), (7.0, 0.014), (7.45, 0.0)])
BRIDGE = pchip([(1.7, 0.314), (2.6, 0.285), (4.0, 0.19), (5.2, 0.10), (6.5, 0.035), (7.0, 0.012), (7.5, 0.0)])
SEAT_F = 180

# Light and material channels (seconds). The card stays at 0 through S2: at low strength it read as a grey slab
# behind the Bridge (proof f73), so its light arrives on the S2->S3 cut. Rim leads the key by ~1 s (cinematic-ident T-LIGHT-05); the card behind the
# pieces is the light seen through the gaps; faces rise to the brand gradient in the arc; the exit takes the faces and
# the type first and the light in the cuts last (board C12).
RIM = pchip([(0.25, 0), (1.2, 700), (1.8, 900), (4.0, 900), (5.2, 800), (6.5, 600), (7.2, 500), (8.0, 500),
             (9.2, 200), (10.4, 0)])
KEY = pchip([(0.9, 0), (1.9, 160), (3.2, 70), (4.0, 50), (5.2, 40), (6.5, 30), (7.2, 25), (8.0, 20), (9.2, 8),
             (10.4, 0)])
CARD = pchip([(3.38, 0), (3.42, 1.0), (4.0, 2.5), (5.2, 5), (6.5, 9), (7.2, 12), (7.6, 10), (8.0, 6), (9.2, 3), (10.4, 1.0),
              (14.2, 1.0), (14.55, 1.4), (14.95, 0)])
CARD_COL = colour([(0, "#FFF4E2"), (9.2, "#FFF4E2"), (10.4, "#FFFFFF"), (14.2, "#FFFFFF"), (14.6, "#FFE6C4")])
FACE = pchip([(7.6, 0), (8.0, 0.1), (9.2, 0.45), (10.4, 1.0), (14.2, 1.0), (14.6, 0.12), (14.9, 0)])
ALBEDO = pchip([(8.0, 0.8), (9.2, 0.45), (10.4, 0.0)])
WORLD = colour([(0, "#000000"), (1.0, "#060302"), (8.0, "#060302"), (9.2, "#030101"), (10.4, "#000000")])
GROUND = pchip([(8.4, 1.0), (10.0, 0.0)])
TYPE = pchip([(10.6, 0.0), (12.1, 1.0), (14.2, 1.0), (14.6, 0.1), (14.9, 0.0)])   # display level; emission = l^2.2


# ------------------------------------------------------------------ cameras
def orbit(tgt, az, el, dist):
    a, e = math.radians(az), math.radians(el)
    return tuple(Vector(tgt) + dist * Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))))


def to_orbit(loc, tgt):
    d = Vector(loc) - Vector(tgt)
    return math.degrees(math.atan2(d.x, -d.y)), math.degrees(math.asin(d.z / d.length)), d.length


_s2, _t2 = Vector((*SB.px(*SB.S2),)), Vector((*SB.px(*SB.T2),))
SEAM = Vector(((_s2.x + _t2.x) / 2, 0, (_s2.y + _t2.y) / 2))
SEAM_U = Vector((_s2.x - _t2.x, 0, _s2.y - _t2.y)).normalized()
SEAM_CAM = SEAM - SEAM_U * 0.35 + Vector((0, -1.1, 0))
LK = SB.LK
C04_T = (0.05, 0, ZM + 0.12)
C04_AZ, C04_EL, C04_D = to_orbit((-1.6, -2.6, ZB + 0.12), C04_T)
C08_T = (0.0, 0, ZM)
A7_AZ, A7_EL, A7_D = -18.0, -1.0, 2.6
LK_AZ, LK_EL, LK_D = to_orbit(LK["loc"], LK["tgt"])


def push(loc, tgt, k):
    return tuple(Vector(tgt) + (Vector(loc) - Vector(tgt)) * k)


# shots: (name, first, last, board panels, note, fn(u) -> (loc, tgt, lens)); u runs 0..1 over the shot
SHOTS = [
    ("S1", 1, 52, "C01-C02", "wide, low three-quarter; slow creep in (ease in)",
     lambda u: (tuple(Vector((-1.00, -2.63, ZB + 0.05)).lerp(Vector((-0.93, -2.45, ZB + 0.05)), E.ease_in_power(u, 2))),
                (0.08, 0, ZM + 0.22), 30.0)),
    ("S2", 53, 81, "C03", "floor level, 45 mm, on the Bridge as it starts to rise; drifts in and tilts up with it",
     lambda u: (tuple(Vector((-0.58, -1.56, ZB + 0.03)).lerp(Vector((-0.53, -1.45, ZB + 0.035)), u)),
                tuple(Vector((-0.06, 0, 0.02)).lerp(Vector((-0.04, 0, 0.08)), u)), 45.0)),
    ("S3", 82, 114, "C04", "wide, low; slow arc to the right (8 deg)",
     lambda u: (orbit(C04_T, C04_AZ - 3.0 + 8.0 * u, C04_EL, C04_D), C04_T, 28.0)),
    ("S4", 115, 141, "C05", "cut to the reverse three-quarter, slightly higher, 35 mm; slow push",
     lambda u: (push((1.05, -2.3, ZB + 0.38), (0, 0, ZM + 0.04), 1.05 - 0.08 * u), (0, 0, ZM + 0.04), 35.0)),
    ("S5", 142, 165, "C06", "back to the left three-quarter, pushing in",
     lambda u: (push((-1.1, -2.4, ZB + 0.2), (0, 0, ZM + 0.05), 1.06 - 0.11 * u), (0, 0, ZM + 0.05), 35.0)),
    ("S6", 166, 182, "C07", "85 mm macro looking up the Bridge-Orange seam, drifting up the diagonal",
     lambda u: (tuple(SEAM_CAM + SEAM_U * (-0.015 + 0.045 * u)), tuple(SEAM + SEAM_U * (-0.015 + 0.045 * u)), 85.0)),
    ("S7", 183, 360, "C08-C12", "arc to frontal (f183-250, min-jerk; distance and lens eased in log), then locked",
     None),
]
ARC_END = 250


def s7(f):
    u = E.min_jerk(min(1.0, (f - 183) / (ARC_END - 183)))
    tgt = Vector(C08_T).lerp(Vector(LK["tgt"]), u)
    az = A7_AZ + (LK_AZ - A7_AZ) * u
    el = A7_EL + (LK_EL - A7_EL) * u
    d = math.exp(math.log(A7_D) + (math.log(LK_D) - math.log(A7_D)) * u)
    lens = math.exp(math.log(48.0) + (math.log(LK["lens"]) - math.log(48.0)) * u)
    return orbit(tgt, az, el, d), tuple(tgt), lens


def camera(f):
    for name, a, b, _, _, fn in SHOTS:
        if a <= f <= b:
            if name == "S7":
                return name, s7(f)
            return name, fn((f - a) / max(1, b - a))
    raise ValueError(f)


# ------------------------------------------------------------------ clearance (2D, the pieces share their depth)
def _pip(p, poly, eps=1e-7):
    """Strictly inside (points on an edge are not inside)."""
    for a, b in zip(poly, poly[1:] + poly[:1]):
        if _seg_dist(p, a, b) < eps:
            return False
    c, j = False, len(poly) - 1
    for i in range(len(poly)):
        if (poly[i].y > p.y) != (poly[j].y > p.y) and \
           p.x < (poly[j].x - poly[i].x) * (p.y - poly[i].y) / (poly[j].y - poly[i].y) + poly[i].x:
            c = not c
        j = i
    return c


def _seg_dist(p, a, b):
    ab = b - a
    u = max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared))
    return (a + ab * u - p).length


def clearance(pa, pb):
    """Min distance between two polygons; negative when a vertex of one is strictly inside the other."""
    if any(_pip(p, pb) for p in pa) or any(_pip(p, pa) for p in pb):
        return -1.0
    ea, eb = list(zip(pa, pa[1:] + pa[:1])), list(zip(pb, pb[1:] + pb[:1]))
    d = min(min(_seg_dist(p, a, b) for a, b in eb) for p in pa)
    return min(d, min(min(_seg_dist(p, a, b) for a, b in ea) for p in pb))


def offsets(t):
    p, s = PILLAR(t), BRIDGE(t)
    return {"RedPillar": (-p, 0.0), "OrangePillar": (p, 0.0), "Bridge": (-s * BIS.x, -s * BIS.y)}


# ------------------------------------------------------------------ build + keys
def key_all(S):
    sc = bpy.context.scene
    cam = S["cam"]
    cam.rotation_mode = "QUATERNION"
    w = sc.world
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    gm = S["ground"].active_material
    gp = next(n for n in gm.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    # The floor fades through a mix to black: scaling Base Color and Specular to 0 left a strong grazing reflection
    # (Principled Fresnel), which then popped off when the floor was hidden (v01 pass 1: luma 37 -> 17 at f239-240).
    gnt = gm.node_tree
    g_out = next(n for n in gnt.nodes if n.type == "OUTPUT_MATERIAL")
    g_blk = gnt.nodes.new("ShaderNodeEmission")
    g_blk.inputs["Strength"].default_value = 0.0
    g_mix = gnt.nodes.new("ShaderNodeMixShader")
    gnt.links.new(gp.outputs[0], g_mix.inputs[1])
    gnt.links.new(g_blk.outputs[0], g_mix.inputs[2])
    gnt.links.new(g_mix.outputs[0], g_out.inputs["Surface"])
    mark_bsdf, mark_mix = S["mat_mark"].node_tree.nodes["bsdf"], S["mat_mark"].node_tree.nodes["albedo"]
    type_bsdf = [m.node_tree.nodes["bsdf"] for m in (S["mat_micaf"], S["mat_studios"])]
    card_e = S["mat_card"].node_tree.nodes["emit"]
    qprev = None
    log = []
    for f in range(1, N + 1):
        t = t_of(f)
        for k, (ox, oz) in offsets(t).items():
            o = S["pieces"][k]
            o.location = (ox, SB.DEPTH / 2 * THICK, oz)
            o.keyframe_insert("location", frame=f)
        shot, (loc, tgt, lens) = camera(f)
        cam.location = loc
        q = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y")
        if qprev is not None and q.dot(qprev) < 0:
            q.negate()
        qprev = q
        cam.rotation_quaternion = q
        cam.data.lens = lens
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_quaternion", frame=f)
        cam.data.keyframe_insert("lens", frame=f)
        S["rim"].data.energy = RIM(t)
        S["key"].data.energy = KEY(t)
        S["rim"].data.keyframe_insert("energy", frame=f)
        S["key"].data.keyframe_insert("energy", frame=f)
        cs = CARD(t)
        card_e.inputs["Strength"].default_value = cs
        card_e.inputs["Color"].default_value = (*CARD_COL(t), 1)
        card_e.inputs["Strength"].keyframe_insert("default_value", frame=f)
        card_e.inputs["Color"].keyframe_insert("default_value", frame=f)
        S["card"].hide_render = cs <= 1e-4
        S["card"].keyframe_insert("hide_render", frame=f)
        mark_bsdf.inputs["Emission Strength"].default_value = FACE(t)
        mark_mix.inputs["Fac"].default_value = ALBEDO(t)
        mark_bsdf.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
        mark_mix.inputs["Fac"].keyframe_insert("default_value", frame=f)
        tl = TYPE(t)
        for b in type_bsdf:
            b.inputs["Emission Strength"].default_value = tl ** 2.2
            b.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
        for o in S["type"]:
            o.hide_render = tl <= 1e-4
            o.keyframe_insert("hide_render", frame=f)
        bg.inputs["Color"].default_value = (*WORLD(t), 1)
        bg.inputs["Color"].keyframe_insert("default_value", frame=f)
        g = GROUND(t)
        g_mix.inputs["Fac"].default_value = 1.0 - g
        g_mix.inputs["Fac"].keyframe_insert("default_value", frame=f)
        S["ground"].hide_render = g <= 1e-4
        S["ground"].keyframe_insert("hide_render", frame=f)
        off = offsets(t)
        polys = {k: [p + Vector(off[k]) for p in POLY[k]] for k in POLY}
        rec = {"f": f, "t": round(t, 4), "shot": shot, "pillar": round(PILLAR(t), 5), "bridge": round(BRIDGE(t), 5),
               "lens": round(lens, 2), "rim": round(RIM(t), 1), "key": round(KEY(t), 1), "card": round(cs, 3),
               "face": round(FACE(t), 3), "type": round(tl, 3), "ground": round(g, 3)}
        if f < SEAT_F:
            rec["gap_red_bridge_mm"] = round(clearance(polys["RedPillar"], polys["Bridge"]) * 1000, 3)
            rec["gap_bridge_orange_mm"] = round(clearance(polys["Bridge"], polys["OrangePillar"]) * 1000, 3)
        log.append(rec)
    for a in bpy.data.actions:
        for fc in a.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"
    return log


def main():
    a = bl.args_after_dashes()
    out = (PROD / a[a.index("--out") + 1]).resolve() if not a[a.index("--out") + 1].startswith("/") \
        else pathlib.Path(a[a.index("--out") + 1])
    out.mkdir(parents=True, exist_ok=True)
    S = SB.build()
    # the storyboard's static state for C (hides A/B objects, thick pieces, card depth), then the world once
    SB.apply(S, dict(objs="pieces", thick=THICK, ground=True, world="#000000", cam=dict(loc=(0, -3, 0), tgt=(0, 0, 0),
                                                                                       lens=30)))
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, N
    settings = bl.set_stage("blocking", res=(W, H),
                            samples=int(a[a.index("--samples") + 1]) if "--samples" in a else None)
    bpy.context.view_layer.material_override = None   # clay off: C is about the light in the gaps (as v14)
    settings["clay"] = False
    settings["note"] = "clay override removed; Standard view + Fog Glow (sb_build) as the C board"
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    log = key_all(S)
    (out / "blocking_log.json").write_text(json.dumps({
        "director": "make a motion test of direction C (4 Dec 2026)", "fps": FPS, "frames": N, "res": [W, H],
        "seat_frame": SEAT_F, "arc_end": ARC_END, "bridge_axis_deg": round(math.degrees(math.atan2(BIS.y, BIS.x)), 3),
        "shots": [dict(name=s[0], first=s[1], last=s[2], board=s[3], note=s[4]) for s in SHOTS],
        "settings": settings, "frames_log": log}, indent=1))
    bl.save(str(out / "blocking_c.blend"))
    # plan files for QC (per shot for the camera, all frames for the pieces)
    sc.frame_set(N)
    bpy.context.view_layer.update()
    homes = {k: [v for row in S["pieces"][k].matrix_world for v in row] for k in POLY}
    trk = out / "tracks"
    bl.export_track(str(trk / "pieces.json"), ["Cam", "RedPillar", "Bridge", "OrangePillar"], frames=range(1, N + 1),
                    extra={"targets": homes})
    for name, f0, f1, *_ in SHOTS:
        bl.export_track(str(trk / f"cam_{name}.json"), ["Cam", "Bridge"], frames=range(f0, f1 + 1))
    (out / "cutlist.json").write_text(json.dumps({
        "track": "tracks/pieces.json", "subject": "Bridge",
        "shots": [dict(name=s[0], camera="Cam", start=s[1], end=s[2], track=f"tracks/cam_{s[0]}.json",
                       **({} if i == 0 else {"cut_in": "break"})) for i, s in enumerate(SHOTS)]}, indent=1))
    if "--no-render" in a:
        return
    if "--range" in a:   # re-render a span into frames/ (the pass-1 log is kept by the caller)
        lo, hi = (int(x) for x in a[a.index("--range") + 1].split("-"))
        frames, sub = list(range(lo, hi + 1)), "frames"
    elif "--frames" in a:
        frames = [int(x) for x in a[a.index("--frames") + 1].split(",")]
        sub = "proof"
    elif "--every" in a:
        k = int(a[a.index("--every") + 1])
        frames = sorted(set(list(range(1, N + 1, k)) + [N]))
        sub = "proof"
    else:
        frames, sub = list(range(1, N + 1)), "frames"
    t0 = time.time()
    r = bl.render_frames(str(out / sub), frames=frames, settings=settings)
    print("SF_DONE", len(r["frames"]), "frames", round(time.time() - t0, 1), "s; median", r.get("median_s_per_frame"),
          flush=True)


if __name__ == "__main__":  # importable by blocking_b.py (4 Dec 2026)
    main()
