"""Camera rigs as computed plans, baked per frame (Blender 3.6+).

Each rig computes the camera's position and orientation for every frame from
explicit timing curves, bakes LINEAR keys, and returns the plan. Nothing is
left to F-curve handles, so the QC tools measure exactly what was designed.

Rigs
- dolly_track: camera on a smoothed, arc-length-parametrised path, aiming at a
  fixed point, a moving subject, or an aim path, with optional operator lag.
- orbit: arc around a pivot with eased angle, optional rise and radius change.
- crane_ascent: rise from eye level to altitude with a separately timed tilt,
  the horizon-to-cloud ascent recipe (overlapping, not simultaneous, moves).

Usage inside a Blender script:
    import sys, pathlib
    for _p in pathlib.Path(__file__).resolve().parents:
        if (_p / "lib" / "starframe").is_dir(): sys.path.insert(0, str(_p / "lib")); break
    sys.path.insert(0, "<skill>/scripts"); import camera_rigs as R
    plan = R.dolly_track(cam, [(..), (..)], range(1, 73), aim_point=(0, 0, 1))
"""
import math
import pathlib
import sys

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

import mathutils  # noqa: E402

from starframe import bl  # noqa: E402
from starframe import easing as E  # noqa: E402


def _curve(timing, ramp=(0.25, 0.25)):
    if callable(timing):
        return timing
    if timing == "cruise":
        return E.cruise_profile(*ramp)
    return E.CURVES[timing]


def _aim_quat(loc, target, roll_deg=0.0):
    d = mathutils.Vector(target) - mathutils.Vector(loc)
    q = d.to_track_quat("-Z", "Y")
    if roll_deg:
        q = q @ mathutils.Quaternion((0, 0, 1), math.radians(roll_deg))
    return q


def smooth_follow(points, fps=24.0, lag_s=0.25, substeps=16, preroll=None):
    """Critically damped follow of a moving 3D point: an operator who keeps
    the subject framed but reacts with a small, consistent lag. lag_s ~ time
    to catch up 98 % of a sudden change. lag_s=0 returns the input.
    preroll (frames, default 2*lag): the subject's first motion is extended
    backwards linearly and the follower runs on it first, so a subject that
    is ALREADY moving at frame 1 is already being followed (no start-up
    acceleration step: measured CAM-ANG-KICK at frame 3 without it)."""
    if lag_s <= 0:
        return [tuple(p) for p in points]
    pts = [tuple(p) for p in points]
    n_pre = int(round(2 * lag_s * fps)) if preroll is None else int(preroll)
    if n_pre > 0 and len(pts) > 1:
        d = [pts[1][k] - pts[0][k] for k in range(3)]
        pts = [tuple(pts[0][k] - d[k] * j for k in range(3)) for j in range(n_pre, 0, -1)] + pts
    w = 4.0 / lag_s
    dt = 1.0 / (fps * substeps)
    x = list(pts[0])
    v = [(pts[1][k] - pts[0][k]) * fps for k in range(3)] if n_pre > 0 and len(pts) > 1 else [0.0, 0.0, 0.0]
    out = []
    points = pts
    for i, p in enumerate(points):
        out.append(tuple(x))
        nxt = points[min(i + 1, len(points) - 1)]
        for s in range(substeps):
            a_ = s / substeps
            tgt = [p[k] + (nxt[k] - p[k]) * a_ for k in range(3)]
            for k in range(3):
                acc = w * w * (tgt[k] - x[k]) - 2 * w * v[k]
                v[k] += acc * dt
                x[k] += v[k] * dt
    return out[n_pre:]


def dolly_track(cam, path_pts, frames, aim_point=None, aim_path=None, aim_fn=None,
                timing="cruise", ramp=(0.25, 0.25), aim_lag_s=0.0, lens=None, roll_deg=0.0):
    frames = list(frames)
    n = len(frames)
    fps = bpy_fps()
    path = E.ArcLengthPath(E.catmull_rom(path_pts))
    curve = _curve(timing, ramp)
    locs = [path.at(curve(i / (n - 1))) for i in range(n)]
    if aim_fn is not None:
        aims = [tuple(aim_fn(f)) for f in frames]
    elif aim_path is not None:
        ap = E.ArcLengthPath(E.catmull_rom(aim_path))
        aims = [ap.at(curve(i / (n - 1))) for i in range(n)]
    else:
        aims = [tuple(aim_point)] * n
    aims = smooth_follow(aims, fps, aim_lag_s)
    plan = []
    for f, loc, aim in zip(frames, locs, aims):
        st = {"frame": f, "loc": loc, "rot": _aim_quat(loc, aim, roll_deg), "aim": aim}
        if lens:
            st["lens"] = lens
        plan.append(st)
    _bake(cam, plan)
    return plan


def orbit(cam, center, radius, start_deg, end_deg, frames, height=(1.5, 1.5), timing="min_jerk",
          aim_offset=(0, 0, 0), radius_end=None, lens=None):
    frames = list(frames)
    n = len(frames)
    curve = _curve(timing)
    plan = []
    for i, f in enumerate(frames):
        t = curve(i / (n - 1))
        a = math.radians(E.lerp(start_deg, end_deg, t))
        r = E.lerp(radius, radius_end if radius_end is not None else radius, t)
        h = E.lerp(height[0], height[1], t)
        loc = (center[0] + r * math.cos(a), center[1] + r * math.sin(a), center[2] + h)
        aim = tuple(c + o for c, o in zip(center, aim_offset))
        st = {"frame": f, "loc": loc, "rot": _aim_quat(loc, aim), "aim": aim}
        if lens:
            st["lens"] = lens
        plan.append(st)
    _bake(cam, plan)
    return plan


def crane_ascent(cam, frames, start, end, pitch_deg=(0.0, 8.0), yaw_deg=0.0,
                 rise=("min_jerk", 0.10, 1.00), tilt=("min_jerk", 0.0, 0.80), via=None, lens=None):
    """Horizon-to-cloud ascent.

    rise/tilt: (curve, start_frac, end_frac). The tilt starts first (the eye
    leads, the body follows) and finishes before the rise lands, so the
    picture settles on a composed horizon instead of stopping mid-gesture.
    pitch_deg: camera pitch above the horizontal at start / end (+ = up).
    via: optional intermediate crane positions (arc instead of a lift).
    Camera orientation is yaw/pitch only (roll stays 0: a level horizon).
    """
    frames = list(frames)
    n = len(frames)
    path = E.ArcLengthPath(E.catmull_rom([start] + list(via or []) + [end]))
    rc, r0, r1 = rise
    tc, t0, t1 = tilt
    rcurve, tcurve = _curve(rc), _curve(tc)
    plan = []
    for i, f in enumerate(frames):
        u = i / (n - 1)
        loc = path.at(rcurve(E.remap(u, r0, r1)))
        p = E.lerp(pitch_deg[0], pitch_deg[1], tcurve(E.remap(u, t0, t1)))
        rot = mathutils.Euler((math.radians(90 + p), 0.0, math.radians(yaw_deg)), "XYZ").to_quaternion()
        st = {"frame": f, "loc": loc, "rot": rot, "pitch": p}
        if lens:
            st["lens"] = lens
        plan.append(st)
    _bake(cam, plan)
    return plan


def bpy_fps():
    import bpy
    sc = bpy.context.scene
    return sc.render.fps / sc.render.fps_base


def _bake(cam, plan):
    by_frame = {st["frame"]: st for st in plan}
    bl.bake(cam, [st["frame"] for st in plan], lambda f: by_frame[f])
