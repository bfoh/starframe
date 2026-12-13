"""OFFICIAL TIPSY TV, Pilot 001 V2, PROOF 01: the 7-second impossible-perspective reveal.

Global film frames 144-311 (6.0-13.0 s at 24 fps); the scene's frame numbers ARE the
global frame numbers, so local frame = f - 144. The five TIPSY letters are built ONCE from
the cleaned trace of the selected logo (brand/tipsy_clean.json), placed exactly as in the
logo, and never moved: only the camera moves (handoff Step 3: "do not animate individual
letter positions"). No mesh swaps, no scaling, no cuts.

    blender36 -b --factory-startup --python-exit-code 1 --python proof01_scene.py -- \
        --out DIR --stage blocking|motion --render 1 [--res 960x540] \
        --opt look=clay|lit|id --opt path=v1 [--opt scout=1]

look=clay  neutral clay on letters and floor, one soft key + sky fill (Version A)
look=lit   brushed silver-white metal, deep navy world, red strip left, warm-gold strip right
           (stand-ins for the portal's red and gold edges, which are off-frame here) (Version B)
look=id    flat emission ID pass for the legibility measurement: letter i's FRONT faces in
           red = 40*(i+1), its BACK faces in green = 40*(i+1), everything else black;
           Raw view transform, 1 sample, no filter: exact codes
scout=1    frames 1..N are static scouting views (SCOUTS below), no blur: a location scout

Units: metres. Cap height H (default 20 m); word ~4.27 H wide, centred on x = 0; front faces
on y = 0 facing -Y, extrusion to y = +depth; baseline on the floor z = 0.
"""
import json
import math
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve()
ROOT = next(p for p in HERE.parents if (p / "lib" / "starframe").is_dir())
sys.path.insert(0, str(ROOT / "lib"))
SK = ROOT / ".claude" / "skills"
for s in ("studio-identity-typography", "3d-modeling-materials", "cinematic-lighting-vfx", "cinematography"):
    sys.path.insert(0, str(SK / s / "scripts"))

import bpy  # noqa: E402
import mathutils  # noqa: E402
import numpy as np  # noqa: E402

import logo_to_3d as L3  # noqa: E402
from starframe import bl, demo  # noqa: E402

PROD = HERE.parents[1]
G0, G1 = 144, 311          # global frames of the proof
SENSOR = 36.0
NAMES = ["T", "I", "P", "S", "Y"]

# Scouting views: (name, camera position in H units, target in H units, lens mm)
SCOUTS = [
    ("left_end_grazing_low", (-2.5, -0.15, 0.08), (-1.0, 0.1, 0.5), 24),
    ("behind_left_low", (-2.75, 1.1, 0.08), (-1.25, 0.2, 0.5), 24),
    ("under_T_arm_looking_up", (-1.05, -0.3, 0.08), (-1.05, 0.4, 0.7), 24),
    ("in_TI_gap_looking_right", (-1.07, 0.2, 0.08), (-0.4, 0.2, 0.4), 24),
    ("front_left_az70_low", (-3.5, -1.25, 0.15), (-0.5, 0.2, 0.45), 24),
    ("front_left_az55_rising", (-3.25, -2.25, 0.4), (0.0, 0.2, 0.45), 24),
    ("hero_front_left_az35_low", (-2.0, -3.0, 0.3), (-0.1, 0.2, 0.5), 24),
    ("hero_front_left_az30_high", (-1.75, -3.5, 0.6), (0.0, 0.2, 0.5), 24),
    ("above_front_left", (-1.5, -1.0, 2.25), (-0.5, 0.2, 0.5), 24),
    ("right_end_grazing_low", (2.75, -0.15, 0.08), (1.0, 0.1, 0.5), 24),
    ("P_S_gap_floor_up", (0.12, -0.2, 0.06), (0.12, 0.3, 0.9), 24),
    ("behind_centre_low", (0.0, 1.5, 0.1), (0.0, 0.2, 0.5), 24),
    ("hero_front_left_az35_32mm", (-2.4, -3.6, 0.3), (-0.1, 0.2, 0.5), 32),
    ("front_low_centre_far", (0.0, -4.0, 0.15), (0.0, 0.2, 0.5), 24),
    ("left_end_grazing_mid", (-2.6, -0.3, 0.5), (-0.5, 0.15, 0.5), 24),
    ("behind_left_az120", (-3.0, 1.9, 0.2), (-0.6, 0.2, 0.5), 24),
]


# ------------------------------------------------------------------ letters

def load_letters(path, H):
    d = json.load(open(path))
    G = [np.array(g["polys"][0]) for g in d["glyphs"]]
    base = float(np.median([g[:, 1].min() for g in G]))
    top = float(np.median([g[:, 1].max() for g in G]))
    cap = top - base
    s = H / cap
    x0 = min(g[:, 0].min() for g in G)
    x1 = max(g[:, 0].max() for g in G)
    xc = 0.5 * (x0 + x1)
    out = dict(d)
    out["glyphs"] = [dict(g, polys=[[[(x - xc) * s, (y - base) * s] for x, y in p] for p in g["polys"]])
                     for g in d["glyphs"]]
    out["height_m"] = d["height_m"] * s
    out["scale_to_world"] = s
    out["cap_height_m"] = H
    return out


def build_letters(data, H, depth_h, bevel_h, mat):
    hm = data["height_m"]
    objs = L3.build(data, depth_frac=depth_h * H / hm, bevel_frac=bevel_h * H / hm, mat=mat,
                    prefix="L", z_center=0.0, stroke_frac=0.25)
    for o, n in zip(objs, NAMES):
        o.name = n
        o.data.name = n + "_mesh"
    return objs


# ------------------------------------------------------------------ camera path

def smootherstep(x):
    x = min(1.0, max(0.0, x))
    return x * x * x * (x * (6 * x - 15) + 10)


PATHS = {
    # v1: low glide along the left end of the word (behind the face plane at first), a rising
    # arc out to the front-left, and an eased arrival at a low front-left hero view.
    # (local frame, camera position in H, target in H)
    "v1": [
        (0, (1.30, -0.16, 0.05), (0.30, 0.15, 0.55)),
        (40, (0.55, -0.22, 0.07), (-0.45, 0.15, 0.60)),
        (80, (-0.45, -0.45, 0.12), (-0.95, 0.40, 0.60)),
        (110, (-1.25, -1.00, 0.26), (-1.15, 0.20, 0.52)),
        (140, (-1.95, -2.30, 0.38), (-0.35, 0.20, 0.50)),
        (167, (-1.95, -3.00, 0.32), (-0.10, 0.20, 0.50)),
    ],
    # v2 (after v1 read "TIP" at 9.96 s): the camera starts INSIDE the extrusion band (0 < y < depth)
    # beyond the T's left end, where no letter's front or back face can be seen, only side walls;
    # it crosses the front plane at ~10 s and arcs out to the front-left, so the letters open left
    # to right (T first, Y last) and the word completes near 11 s.
    "v2": [
        (0, (-2.60, 0.20, 0.04), (-1.60, 0.20, 0.55)),
        (48, (-2.45, 0.17, 0.09), (-1.40, 0.20, 0.62)),
        (96, (-2.60, -0.15, 0.22), (-1.30, 0.25, 0.55)),
        (120, (-2.75, -1.35, 0.40), (-0.90, 0.20, 0.50)),
        (145, (-2.40, -2.20, 0.38), (-0.35, 0.20, 0.50)),
        (167, (-2.10, -2.70, 0.30), (-0.15, 0.20, 0.50)),
    ],
    # v3 (after v2 read "TIPS" at 8 s: the camera left the band at 7.5 s because v1/v2 timing spread the
    # path by arc length and ignored the key frames). Starts INSIDE the band in the room under the T's
    # right arm, between the T stem and the I (about 12 m wide, crossbar overhead): side walls only.
    # Drifts forward and rises through it, crosses the front plane at ~local 97 (10.0 s), steps out and
    # arcs to the front-left while rising, eases to rest at a low front-left hero view. Keys hit on frame.
    "v3": [
        (0, (-1.30, 0.38, 0.05), (-0.60, 0.24, 0.75)),
        (40, (-1.28, 0.26, 0.11), (-0.55, 0.14, 0.68)),
        (80, (-1.31, 0.10, 0.20), (-0.45, 0.05, 0.58)),
        (100, (-1.38, -0.04, 0.27), (-0.40, 0.08, 0.55)),
        (125, (-1.95, -0.95, 0.45), (-0.45, 0.15, 0.52)),
        (150, (-2.20, -2.05, 0.42), (-0.25, 0.20, 0.50)),
        (167, (-2.15, -2.55, 0.34), (-0.15, 0.20, 0.50)),
    ],
    # v4 (after v3: 6-10 s was one blank wall seen from 1.7 m, and a 54 m/s^2 kick at the exit). A single
    # dolly THROUGH the gap between T and I: from 3 m behind the word, along the room's centre line
    # (10 m wide at the floor), looking up at the crossbar's end, the I and the sky slit; out of the front
    # plane near 10 s; then a rising arc to the front-left. Timing from a smooth speed profile (arc).
    "v4": [
        (0, (-1.50, 0.55, 0.04), (-1.10, 0.40, 0.82)),
        (46, (-1.49, 0.30, 0.09), (-0.98, 0.24, 0.70)),
        (92, (-1.49, 0.02, 0.19), (-0.75, 0.10, 0.57)),
        (120, (-1.74, -0.70, 0.36), (-0.58, 0.15, 0.52)),
        (145, (-1.97, -1.65, 0.39), (-0.32, 0.20, 0.50)),
        (167, (-1.85, -2.12, 0.30), (-0.10, 0.20, 0.50)),
    ],
    # v5 (after v4: the T entered last, full word only at 11.8 s; the end view at ~40 deg showed the I's
    # lit left wall as a "1"): heading turns monotonically 92 -> 30 deg so the T enters with the rest;
    # hero more frontal (~30 deg), sun moved to the front-right so left walls fall into shadow.
    "v5": [
        (0, (-1.50, 0.55, 0.04), (-1.10, 0.42, 0.82)),
        (46, (-1.49, 0.30, 0.09), (-1.00, 0.28, 0.62)),
        (92, (-1.50, 0.02, 0.19), (-1.00, 0.22, 0.52)),
        (120, (-1.85, -0.72, 0.36), (-1.05, 0.18, 0.50)),
        (145, (-1.85, -1.75, 0.40), (-0.45, 0.20, 0.50)),
        (167, (-1.55, -2.35, 0.36), (-0.05, 0.20, 0.50)),
    ],
    # v6 "the gate" (after v5: 7.5-10 s one dark slab, T cropped at the end, 49 deg/s turn). Inside the
    # T-I room looking BACK (+y) and up: the space between the two letters reads as a monumental gate,
    # crossbar overhead. The camera glides backward through it, leaves the face plane near 9.8 s (the gate's
    # sides turn out to be T and I), then pulls back, rises and arcs to a hero view at ~25 deg with the
    # whole word in frame. Heading changes only ~7 -> 30 -> 25 deg.
    "v6": [
        (0, (-1.47, 0.36, 0.05), (-1.40, 0.90, 0.62)),
        (40, (-1.47, 0.18, 0.09), (-1.38, 0.80, 0.55)),
        (90, (-1.48, 0.00, 0.15), (-1.32, 0.70, 0.50)),
        (115, (-1.55, -0.70, 0.27), (-1.00, 0.40, 0.48)),
        (140, (-1.68, -1.80, 0.36), (-0.50, 0.25, 0.50)),
        (167, (-1.70, -2.75, 0.38), (-0.32, 0.20, 0.50)),
    ],
    # v7 (after v6: looking back from inside the 8 m-deep room both walls fall outside a 24 mm frame, so
    # 6-9.5 s was empty sky). v5's passage (up and right at the crossbar's end and the I's top, from 3 m
    # behind the word) with v6's exit and hero; heading turns 95 -> 85 -> 70 -> 45 -> 29 -> 25 deg.
    "v7": [
        (0, (-1.50, 0.55, 0.04), (-1.00, 0.506, 0.75)),
        (46, (-1.49, 0.30, 0.09), (-0.99, 0.344, 0.59)),
        (92, (-1.50, 0.02, 0.19), (-0.95, 0.22, 0.50)),
        (118, (-1.62, -0.80, 0.33), (-0.62, 0.20, 0.48)),
        (140, (-1.70, -1.85, 0.38), (-0.55, 0.20, 0.50)),
        (167, (-1.70, -2.75, 0.38), (-0.32, 0.20, 0.50)),
    ],
    # v8 (after v7: 7.5-9.5 s the I's lit wall filled 60 % of the frame; the end read "T1PSY" because the
    # front-left sun lit the I's left wall as brightly as its face). Aim stays high on the crossbar's end,
    # the I's top and the sky slit between them while the camera RISES through the room (the spec's
    # "passes through negative space and rises", 8-10 s); exit and hero as v7. Clay sun at -15 deg.
    "v8": [
        (0, (-1.50, 0.55, 0.04), (-1.00, 0.506, 0.80)),
        (46, (-1.49, 0.30, 0.10), (-0.98, 0.38, 0.78)),
        (80, (-1.49, 0.10, 0.20), (-0.96, 0.28, 0.68)),
        (100, (-1.53, -0.25, 0.27), (-0.88, 0.22, 0.55)),
        (118, (-1.62, -0.80, 0.33), (-0.62, 0.20, 0.48)),
        (140, (-1.70, -1.85, 0.38), (-0.55, 0.20, 0.50)),
        (167, (-1.70, -2.75, 0.38), (-0.32, 0.20, 0.50)),
    ],
    # v9 (after two blind viewers on v8: 6-9.8 s one near-static slab; reveal right to left in ~1.2 s; the
    # I read as "1" (the crossbar's shadow notched the I's lit left wall); the T cropped to a "Gamma";
    # S tucked behind P at the ~25 deg hero). Front-right key, so every left wall is uniformly in shadow;
    # inside the T-I room the camera looks LEFT and up at the T's lit inner wall and the crossbar, gliding
    # forward and rising past the wall's back edge, the I's shadow band and the front edge; it leaves the
    # face plane near 9.8 s and turns right while retreating, so T and I come first and P S Y follow
    # (reading order), to a near-frontal hero (~10 deg) with the whole word inside the frame.
    "v9": [
        (0, (-1.34, 0.78, 0.05), (-1.95, 0.70, 0.62)),
        (46, (-1.33, 0.42, 0.13), (-1.95, 0.32, 0.66)),
        (88, (-1.31, 0.06, 0.24), (-1.85, 0.02, 0.62)),
        (108, (-1.28, -0.55, 0.32), (-1.20, 0.20, 0.52)),
        (128, (-1.05, -1.60, 0.36), (-0.55, 0.20, 0.48)),
        (148, (-0.78, -2.70, 0.37), (-0.12, 0.20, 0.46)),
        (167, (-0.62, -3.40, 0.36), (-0.02, 0.20, 0.46)),
    ],
    # v9b (v9 blocking: left the face plane at 8.1 s, "IP" readable at 10.0 s, an 85 deg/s aim swing at
    # f210 when the target crossed from the T wall to the word, word high in the end frame): extra aim
    # keys spread the turn, slower glide, end aim raised to centre the word.
    "v9b": [
        (0, (-1.34, 0.78, 0.05), (-1.95, 0.70, 0.62)),
        (46, (-1.33, 0.46, 0.13), (-1.95, 0.38, 0.66)),
        (88, (-1.31, 0.10, 0.24), (-1.88, 0.05, 0.62)),
        (104, (-1.30, -0.30, 0.30), (-1.60, 0.10, 0.56)),
        (120, (-1.18, -1.05, 0.35), (-1.00, 0.20, 0.52)),
        (140, (-0.90, -2.25, 0.37), (-0.35, 0.20, 0.56)),
        (167, (-0.62, -3.40, 0.36), (-0.02, 0.20, 0.62)),
    ],
    # v9c (v9b probes: looking left at the T wall and ending frontal needs a ~105 deg turn after the exit,
    # 55-134 deg/s = a whip). The turn now happens INSIDE the room, while it is still unreadable: from the
    # T's lit inner wall (heading -97) round to looking back along the T-I corridor (heading ~-20), so the
    # camera backs out of the gate and the gate's sides turn out to be T and I; after the exit only ~30 deg.
    "v9c": [
        (0, (-1.34, 0.78, 0.05), (-1.95, 0.70, 0.62)),
        (46, (-1.33, 0.48, 0.13), (-1.90, 0.62, 0.66)),
        (88, (-1.32, 0.16, 0.24), (-1.55, 0.75, 0.60)),
        (104, (-1.30, -0.25, 0.30), (-1.35, 0.70, 0.52)),
        (120, (-1.18, -1.05, 0.35), (-0.95, 0.40, 0.50)),
        (140, (-0.90, -2.25, 0.37), (-0.35, 0.20, 0.56)),
        (167, (-0.62, -3.40, 0.36), (-0.02, 0.20, 0.62)),
    ],
}
PATH_TIMING = {"v3": "keys"}


def _speed_v4(x, glide=0.5, r0=85.0, r1=125.0, peak=5.0, e0=135.0):
    v = glide + (peak - glide) * smootherstep((x - r0) / (r1 - r0))
    return v * (1.0 - smootherstep((x - e0) / (167.0 - e0)))


PATH_SPEED = {"v4": _speed_v4, "v5": _speed_v4,
              "v6": lambda x: _speed_v4(x, glide=0.12, r0=60.0, r1=118.0, peak=5.0, e0=118.0),
              "v7": lambda x: _speed_v4(x, glide=0.5, r0=78.0, r1=118.0, peak=5.0, e0=122.0),
              "v8": lambda x: _speed_v4(x, glide=0.5, r0=74.0, r1=116.0, peak=5.0, e0=122.0),
              "v9": lambda x: _speed_v4(x, glide=1.4, r0=70.0, r1=112.0, peak=4.6, e0=120.0),
              "v9c": lambda x: _speed_v4(x, glide=float(os.environ.get("SF_GLIDE", 0.8)),
                                         r0=float(os.environ.get("SF_R0", 84.0)), r1=118.0, peak=4.6, e0=122.0),
              "v9b": lambda x: _speed_v4(x, glide=float(os.environ.get("SF_GLIDE", 0.8)),
                                         r0=float(os.environ.get("SF_R0", 84.0)), r1=118.0, peak=4.6, e0=122.0)}


def natural_spline(x, Y, end_velocity=None):
    """Cubic spline through (x_i, Y_i) (Y: (n, d)); returns f(xq) -> (m, d). NumPy only
    (Blender's Python has no SciPy). C2-continuous: continuous velocity AND acceleration.
    Natural at the start (the camera is already moving, carried in from Shot 03); at the end
    natural, or clamped to end_velocity (e.g. zeros: an eased arrival)."""
    x = np.asarray(x, float)
    Y = np.asarray(Y, float)
    n = len(x)
    h = np.diff(x)
    A = np.zeros((n, n))
    r = np.zeros((n, Y.shape[1]))
    A[0, 0] = A[-1, -1] = 1.0
    if end_velocity is not None:
        v = np.asarray(end_velocity, float)
        A[-1, -2], A[-1, -1] = h[-1], 2 * h[-1]
        r[-1] = 6 * (v - (Y[-1] - Y[-2]) / h[-1])
    for i in range(1, n - 1):
        A[i, i - 1], A[i, i], A[i, i + 1] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]
        r[i] = 6 * ((Y[i + 1] - Y[i]) / h[i] - (Y[i] - Y[i - 1]) / h[i - 1])
    Mm = np.linalg.solve(A, r)

    def f(xq):
        xq = np.atleast_1d(np.asarray(xq, float))
        k = np.clip(np.searchsorted(x, xq, side="right") - 1, 0, n - 2)
        x0, x1, hk = x[k], x[k + 1], h[k]
        a_ = (x1 - xq) / hk
        b_ = (xq - x0) / hk
        return (a_[:, None] * Y[k] + b_[:, None] * Y[k + 1]
                + ((a_ ** 3 - a_)[:, None] * Mm[k] + (b_ ** 3 - b_)[:, None] * Mm[k + 1]) * (hk ** 2)[:, None] / 6.0)
    return f


def path_samples(keys, H, n_frames=168, speed=None, timing="arc"):
    """Positions/targets per local frame. The path is a C2 cubic spline through the key
    positions (chord-length parameter); the camera moves along it by ARC LENGTH with a
    smooth speed profile (already moving at frame 0, carried in from Shot 03; eased to rest
    at 167), so the timing of the keys sets the shape, the speed profile sets the motion."""
    P = np.array([k[1] for k in keys], float) * H
    T = np.array([k[2] for k in keys], float) * H
    if timing == "keys":
        # each key is HIT at its frame; eased to rest at the last key (zero velocity)
        fr = np.array([k[0] for k in keys], float)
        sp = natural_spline(fr, P, end_velocity=np.zeros(3))
        st = natural_spline(fr, T, end_velocity=np.zeros(3))
        t = np.arange(n_frames, dtype=float)
        pts = sp(np.linspace(0, fr[-1], 2001))
        L = float(np.linalg.norm(np.diff(pts, axis=0), axis=1).sum())
        return sp(t), st(t), {"path_length_m": L, "timing": "keys"}
    ch = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    u = ch / ch[-1]
    sp = natural_spline(u, P)
    st = natural_spline(u, T)
    uu = np.linspace(0, 1, 4001)
    pts = sp(uu)
    L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))])
    t = np.arange(n_frames, dtype=float)
    if speed is None:
        def speed(x):
            v = 0.55 + 0.45 * smootherstep(x / 100.0)
            return v * (1.0 - smootherstep((x - 120.0) / 47.0))
    v = np.array([speed(x) for x in t])
    s = np.concatenate([[0], np.cumsum(0.5 * (v[1:] + v[:-1]))])
    s = s / s[-1] * L[-1]
    ut = np.interp(s, L, uu)
    return sp(ut), st(ut), {"path_length_m": float(L[-1])}


def aim(cam_loc, target):
    d = mathutils.Vector(target) - mathutils.Vector(cam_loc)
    return d.to_track_quat("-Z", "Y")


# ------------------------------------------------------------------ looks

def look_clay(letters, floor):
    m = bl.clay("TipsyClay", value=0.62, roughness=0.6)
    mf = bl.clay("FloorClay", value=0.12, roughness=0.8)
    for o in letters:
        bl.assign(o, m)
    bl.assign(floor, mf)
    bl.world(horizon=(0.035, 0.04, 0.05), zenith=(0.075, 0.085, 0.11), strength=1.0)
    H = 20.0
    # a SUN key from the upper front-left: hard-ish shadows give clay its scale (the crossbar's shadow on
    # the I); the sky world is the fill
    sun = bpy.data.lights.new("SunKey", "SUN")
    sun.energy = float(bpy.context.scene.get("sf_sun", 2.0))
    sun.angle = math.radians(2.0)
    so = bpy.data.objects.new("SunKey", sun)
    bpy.context.scene.collection.objects.link(so)
    # from the upper front-RIGHT (v5): left side walls fall into shadow, so a face never merges with
    # the wall beside it (v4's "T1PSY")
    so.rotation_euler = mathutils.Euler((math.radians(float(bpy.context.scene.get("sf_sun_x", 40))), 0.0,
                                         math.radians(float(bpy.context.scene.get("sf_sun_z", 38)))), "XYZ")
    return {"look": "clay"}


def look_lit(letters, floor, H):
    m = bl.principled("BrushedSilver", base=(0.86, 0.87, 0.9), metallic=1.0, roughness=0.3)
    try:
        b = m.node_tree.nodes.get("Principled BSDF")
        b.inputs["Anisotropic"].default_value = 0.45
    except Exception:
        pass
    for o in letters:
        bl.assign(o, m)
    mf = bl.principled("NavyFloor", base=(0.006, 0.008, 0.02), metallic=0.0, roughness=0.22)
    bl.assign(floor, mf)
    bl.world(color=(0.0025, 0.0035, 0.012), strength=1.0)
    W = 4.27 * H
    # red strip far left, gold strip far right: the portal's edges, off-frame
    bl.area_light("RedEdge", 140000.0, (-0.95 * W, -0.9 * H, 0.75 * H), target=(-0.2 * W, 0.2 * H, 0.45 * H),
                  size=1.2 * H, size_y=0.06 * H, color=(1.0, 0.09, 0.12))
    bl.area_light("GoldEdge", 140000.0, (0.95 * W, -0.9 * H, 0.75 * H), target=(0.2 * W, 0.2 * H, 0.45 * H),
                  size=1.2 * H, size_y=0.06 * H, color=(1.0, 0.62, 0.28))
    bl.area_light("CoolTop", 30000.0, (0.0, 0.6 * H, 3.0 * H), target=(0, 0.2 * H, 0), size=2.0 * H,
                  color=(0.75, 0.82, 1.0))
    bl.area_light("SilverRim", 50000.0, (-0.2 * W, 2.0 * H, 1.2 * H), target=(0, 0, 0.5 * H), size=1.5 * H,
                  color=(0.95, 0.95, 1.0))
    for o in bpy.data.objects:
        if o.type == "LIGHT":
            o.data.cycles.max_bounces = 4
    return {"look": "lit"}


def _sun(name, strength, az_deg, el_deg, color, angle=2.0):
    """Sun lamp shining FROM azimuth az (0 = from the front, -y; -90 = from the left, -x) and elevation el."""
    li = bpy.data.lights.new(name, "SUN")
    li.energy = strength
    li.color = color
    li.angle = math.radians(angle)
    ob = bpy.data.objects.new(name, li)
    bpy.context.scene.collection.objects.link(ob)
    ob.rotation_euler = mathutils.Euler((math.radians(90.0 - el_deg), 0.0, math.radians(az_deg)), "XYZ")
    return ob


def look_lit2(letters, floor, H):
    """Restrained lit look (after lit v1 on path v8: the front-left red strip turned the whole T red, a
    brand-colour change, and anisotropic silver drew radial 'spun metal' swirls on flat faces).
    Warm-white satin letters (the logo's TIPSY is warm white), red only on LEFT-facing walls and gold only
    on RIGHT-facing walls (strips placed side-on, inside the depth band), one soft warm key from the
    front-left like the clay sun, a cool rim from behind, deep navy world and a dark satin floor."""
    m = bl.principled("WarmWhiteSatin", base=(0.80, 0.79, 0.76), metallic=0.0, roughness=0.34)
    try:
        b = m.node_tree.nodes.get("Principled BSDF")
        b.inputs["Specular"].default_value = 0.5
        b.inputs["Clearcoat"].default_value = 0.35
        b.inputs["Clearcoat Roughness"].default_value = 0.08
    except Exception:
        pass
    for o in letters:
        bl.assign(o, m)
    mf = bl.principled("NavyFloor", base=(0.008, 0.011, 0.03), metallic=0.0, roughness=0.42)
    bl.assign(floor, mf)
    bl.world(color=(0.004, 0.006, 0.02), strength=1.0)
    # four directional (sun) lamps, so every letter gets the same light whatever its distance:
    # key: warm, from the front-left and above, the clay sun's direction (-15 deg azimuth, 50 deg up)
    _sun("KeyWarm", 2.0, -15.0, 50.0, (1.0, 0.93, 0.84), angle=3.0)
    # red from the left and gold from the right, low and side-on: they light only left-/right-facing walls
    # and bevels (normal . light = 0 on the faces), echoing the portal's red left and gold right edges
    # samples: v8_lit2 (0.55 from +-90 deg) red/gold too faint; v8_lit2b (0.8 from +-70 deg) washed every
    # face peach-pink. Kept side-on (+-90 deg: zero on the faces), a little stronger. From the front-left
    # camera the gold right walls are never seen: open question for look-dev (motivate it from the portal).
    _sun("RedEdge", 0.9, -90.0, 18.0, (1.0, 0.10, 0.13), angle=4.0)
    _sun("GoldEdge", 0.9, 90.0, 18.0, (1.0, 0.64, 0.30), angle=4.0)
    # cool rim from behind and above: tops and back edges
    _sun("CoolRim", 0.8, 180.0, 35.0, (0.72, 0.80, 1.0), angle=4.0)
    for o in bpy.data.objects:
        if o.type == "LIGHT":
            o.data.cycles.max_bounces = 4
    return {"look": "lit2"}


def look_id(letters, floor):
    sc = bpy.context.scene
    black = bl.emission("ID_black", (0, 0, 0), 0.0)
    for i, o in enumerate(letters):
        front = bl.emission(f"ID_front_{i}", (40 * (i + 1) / 255.0, 0, 0), 1.0)
        back = bl.emission(f"ID_back_{i}", (0, 40 * (i + 1) / 255.0, 0), 1.0)
        me = o.data
        me.materials.clear()
        for m in (black, front, back):
            me.materials.append(m)
        mw = o.matrix_world
        rot = mw.to_3x3()
        for p in me.polygons:
            n = (rot @ p.normal).normalized()
            c = mw @ p.center
            if n.y < -0.999 and abs(c.y) < 1e-3:
                p.material_index = 1
            elif n.y > 0.999:
                p.material_index = 2
            else:
                p.material_index = 0
    bl.assign(floor, black)
    bl.world(color=(0, 0, 0), strength=0.0)
    return {"look": "id"}


def id_after_stage(args):
    sc = bpy.context.scene
    sc.view_settings.view_transform = "Raw"
    sc.view_settings.look = "None"
    sc.render.use_motion_blur = False
    sc.render.dither_intensity = 0.0
    c = sc.cycles
    c.samples = 1
    c.use_adaptive_sampling = False
    c.use_denoising = False
    c.filter_width = 0.01
    c.max_bounces = 0
    bpy.context.view_layer.material_override = None


# ------------------------------------------------------------------ logs

def camera_log(cam, letters, frames, H, out_dir, focus_targets):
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
    fps = sc.render.fps
    for f in frames:
        sc.frame_set(f)
        mw = cam.matrix_world
        loc = mw.translation.copy()
        fwd = -(mw.to_3x3() @ mathutils.Vector((0, 0, 1)))
        eul = mw.to_euler("XYZ")
        dists = []
        inside = False
        for tr in trees:
            hit = tr.find_nearest(loc)
            dists.append(hit[3] if hit[0] is not None else 1e9)
            # parity test: count hits along +x; odd = inside this solid
            n_hit, o_ = 0, loc.copy()
            for _ in range(64):
                h = tr.ray_cast(o_, mathutils.Vector((1.0, 0.000123, 0.000071)))
                if h[0] is None:
                    break
                n_hit += 1
                o_ = h[0] + mathutils.Vector((1e-4, 0, 0))
            inside = inside or (n_hit % 2 == 1)
        lens = cam.data.lens
        rows.append({"frame_global": f, "frame_local": f - G0, "time_global_s": round(f / fps, 4),
                     "x": loc.x, "y": loc.y, "z": loc.z,
                     "rot_x_deg": math.degrees(eul.x), "rot_y_deg": math.degrees(eul.y),
                     "rot_z_deg": math.degrees(eul.z),
                     "pitch_deg": math.degrees(math.asin(max(-1, min(1, fwd.z)))),
                     "heading_deg": math.degrees(math.atan2(fwd.x, fwd.y)),
                     "lens_mm": lens, "hfov_deg": math.degrees(2 * math.atan(SENSOR / 2 / lens)),
                     "vfov_deg": math.degrees(2 * math.atan(SENSOR * 9 / 16 / 2 / lens)),
                     "focus_m": (mathutils.Vector(focus_targets[f]) - loc).length,
                     "nearest_letter": NAMES[int(np.argmin(dists))],
                     "clearance_m": -min(dists) if inside else min(dists), "inside_solid": inside,
                     "height_m": loc.z, "fwd": [fwd.x, fwd.y, fwd.z]})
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
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "camera_log.json"), "w") as fh:
        json.dump({"cap_height_m": H, "fps": fps, "sensor_mm": SENSOR, "frames": rows}, fh, indent=0)
    keys = list(rows[0].keys())
    with open(os.path.join(out_dir, "camera_log.csv"), "w") as fh:
        fh.write(",".join(keys) + "\n")
        for r in rows:
            fh.write(",".join(f"{r[k]:.4f}" if isinstance(r[k], float) else str(r[k]) for k in keys) + "\n")
    return rows


# ------------------------------------------------------------------ build

ROOM_SCOUTS = [
    ("room_up_back_diag_18", (-1.45, 0.08, 0.04), (-1.05, 0.40, 0.70), 18),
    ("room_up_back_diag_24", (-1.45, 0.08, 0.04), (-1.05, 0.40, 0.70), 24),
    ("room_corridor_back_18", (-1.30, -0.02, 0.06), (-1.22, 0.60, 0.30), 18),
    ("room_corridor_back_low_up_18", (-1.30, 0.02, 0.03), (-1.20, 0.50, 0.55), 18),
    ("room_up_arm_18", (-1.42, 0.20, 0.05), (-1.30, 0.22, 0.95), 18),
    ("room_along_x_up_18", (-1.50, 0.20, 0.05), (-0.70, 0.22, 0.55), 18),
    ("room_back_corner_out_18", (-1.10, 0.36, 0.05), (-1.50, 0.05, 0.55), 18),
    ("room_up_back_left_18", (-1.10, 0.05, 0.05), (-1.55, 0.40, 0.70), 18),
    ("room_mid_up_diag_left_20", (-1.25, 0.10, 0.12), (-1.55, 0.45, 0.75), 20),
    ("room_low_corridor_out_back_20", (-1.30, 0.05, 0.04), (-1.25, 0.70, 0.40), 20),
    ("room_floor_up_steep_18", (-1.28, 0.20, 0.02), (-1.20, 0.25, 1.00), 18),
    ("room_entrance_up_right_20", (-1.35, 0.30, 0.05), (-0.95, 0.45, 0.60), 20),
]


def build(a):
    o = a.opts
    H = float(o.get("H", 20.0))
    depth_h = float(o.get("depth", 0.40))
    bevel_h = float(o.get("bevel", 0.012))
    look = o.get("look", "clay")
    scout = o.get("scout", "0") == "1"
    logo = o.get("logo", str(PROD / "brand" / "tipsy_clean.json"))
    data = load_letters(logo, H)
    scouts = ROOM_SCOUTS if o.get("scout") == "room" else SCOUTS
    scout = scout or o.get("scout") == "room"
    if scout:
        f0, f1 = 1, len(scouts)
    else:
        f0, f1 = G0, G1
    bl.reset(fps=24, frame_start=f0, frame_end=f1)
    letters = build_letters(data, H, depth_h, bevel_h, None)
    floor = bl.plane("Floor", size=60 * H, location=(0, 0, 0))
    sc_ = bpy.context.scene
    for k in ("sun", "sun_x", "sun_z"):
        if k in o:
            sc_["sf_" + k] = float(o[k])
    if look == "clay":
        info = look_clay(letters, floor)
    elif look == "lit":
        info = look_lit(letters, floor, H)
    elif look == "lit2":
        info = look_lit2(letters, floor, H)
    else:
        info = look_id(letters, floor)
    cam = bl.add_camera("Camera", lens=24.0, sensor=SENSOR, clip_end=100 * H)
    cam.data.clip_start = 0.05
    cam.data.sensor_fit = "HORIZONTAL"
    frames = list(range(f0, f1 + 1))
    focus = {}
    if scout:
        def at(f):
            n, p, t, lens = scouts[f - 1]
            loc = tuple(c * H for c in p)
            focus[f] = tuple(c * H for c in t)
            return {"loc": loc, "rot": aim(loc, focus[f]), "lens": float(lens)}
        bl.bake(cam, frames, at)
        meta = {"scouts": [s_[0] for s_ in scouts]}
    else:
        keys = PATHS[o.get("path", "v1")]
        pv = o.get("path", "v1")
        P, T, meta = path_samples(keys, H, timing=PATH_TIMING.get(pv, "arc"), speed=PATH_SPEED.get(pv))
        lens = float(o.get("lens", 24.0))

        def at(f):
            i = f - G0
            focus[f] = tuple(T[i])
            return {"loc": tuple(P[i]), "rot": aim(P[i], T[i]), "lens": lens}
        bl.bake(cam, frames, at)
        meta["keys"] = keys
        meta["lens_mm"] = lens
    bpy.context.scene.camera = cam
    rows = camera_log(cam, letters, frames, H, a.out, focus)
    # front-face outlines in world space for the legibility measurement (word_legibility.py)
    outlines = {}
    for n, g in zip(NAMES, data["glyphs"]):
        outlines[n] = [[[x, 0.0, y] for x, y in p] for p in g["polys"]]
    with open(os.path.join(a.out, "letters_world.json"), "w") as fh:
        json.dump({"names": NAMES, "cap_height_m": H, "depth_m": depth_h * H, "bevel_m": bevel_h * H,
                   "front_plane_y": 0.0, "outlines": outlines, "id_codes": {n: 40 * (i + 1) for i, n in enumerate(NAMES)},
                   "logo": logo, "logo_sha256": data.get("source_sha256"), "scale_to_world": data["scale_to_world"]},
                  fh)
    spec = {"name": "tipsy_proof01" + ("_scout" if scout else ""), "track": ["Camera"] + NAMES, "points": NAMES,
            "frames": frames,
            "extra": dict(meta, look=look, cap_height_m=H, depth_m=depth_h * H, global_frames=[f0, f1],
                          min_clearance_m=min(r["clearance_m"] for r in rows),
                          min_clearance_frame=min(rows, key=lambda r: r["clearance_m"])["frame_global"]),
            "qc": []}
    if o.get("frames"):
        fl = o["frames"]
        if fl.startswith("every"):
            k = int(fl[5:])
            want = set(range(f0, f1 + 1, k)) | {144, 180, 216, 239, 252, 264, 276, 288, 311, f1}
        else:
            want = {int(x) for x in fl.split(",")}
        spec["render_frames"] = sorted(f for f in want if f0 <= f <= f1)
    if look == "id":
        spec["after_stage"] = id_after_stage
    elif look == "clay" and o.get("override", "0") == "1":
        pass
    return spec


if __name__ == "__main__":  # importable by geometry_inspection.py
    demo.main(build)
