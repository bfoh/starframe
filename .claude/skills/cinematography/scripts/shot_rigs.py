"""Shot rigs with a deliberate framing, built on camera_rigs (Blender 3.6+).

camera_rigs.py moves the camera along a path and aims it. These rigs start
from what the audience must SEE and solve the camera from it:

- dolly_in: push in on a static subject until it fills a target fraction of
  the frame (height or width); the end distance is solved from the lens by
  projecting the subject's bounding box (bisection), and the subject centre is
  held on a chosen screen point the whole move.
- truck_alongside: track a moving subject from a constant offset in its own
  travel frame, so the subject keeps an exact screen position while the
  background passes with parallax. Optionally animates the subject on a path.
- closeup_reveal: start on a macro detail with a shallow depth of field, pull
  back (or push in) to a solved full-subject framing; distance is paced on a
  log scale (image scale changes evenly) and Cycles focus distance / f-stop are
  keyed per frame so focus follows the subject.
- chain / handoff: join several legs (path or orbit) into ONE move with
  continuous position, direction and speed: the legs' tangents (and the aim's
  rate) are blended in arc length (min-jerk weight, monotonic turn), the whole
  curve is re-parametrised by true arc length,
  and a single speed profile (cruise per leg, min-jerk transitions at the
  joins, eased outer ends) is solved so each leg ends on its planned frame.

Every rig samples the move per frame, bakes LINEAR keys (bl.bake) and returns
the plan: a list of dicts (frame, loc, rot, aim, + rig-specific fields).
Framing maths use the pinhole model of world_to_camera_view with a horizontal
sensor fit (bl.add_camera); only the frame ASPECT matters, so a plan solved
before set_stage holds at every stage resolution of the same aspect.

Usage inside a Blender script (see examples/demo_camera_suite.py):
    sys.path.insert(0, "<skill>/scripts"); import shot_rigs as S
    plan = S.dolly_in(cam, bpy.data.objects["Monolith"], range(1, 121), start=(0, -11, 1.6), frac=0.7)
"""
import math
import pathlib
import sys

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(_HERE.parent))

import mathutils  # noqa: E402
import numpy as np  # noqa: E402

import camera_rigs as R  # noqa: E402
from starframe import bl  # noqa: E402
from starframe import easing as E  # noqa: E402

V = mathutils.Vector

# ------------------------------------------------------------ framing maths


def scene_aspect():
    import bpy
    r = bpy.context.scene.render
    return (r.resolution_x * r.pixel_aspect_x) / (r.resolution_y * r.pixel_aspect_y)


def corners_of(subject):
    """World bounding-box corners of an object (evaluated now) or a list of points."""
    if hasattr(subject, "bound_box"):
        return [tuple(c) for c in bl.bbox_world(subject)]
    return [tuple(p) for p in subject]


def project(loc, rot, p, lens, sensor=36.0, aspect=16 / 9):
    """(x, y, depth) of world point p, x/y in 0..1 (as world_to_camera_view,
    horizontal sensor fit). None when p is behind the camera."""
    v = rot.inverted() @ (V(p) - V(loc))
    z = -v.z
    if z <= 1e-9:
        return None
    fx = lens / sensor
    return (0.5 + fx * v.x / z, 0.5 + fx * aspect * v.y / z, z)


def framing(loc, rot, corners, lens, sensor=36.0, aspect=16 / 9):
    """Screen box of a point set: w (fraction of frame width), h (fraction of
    frame height), centre cx, cy. None when any point is behind the camera."""
    pts = [project(loc, rot, c, lens, sensor, aspect) for c in corners]
    if any(p is None for p in pts):
        return None
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return {"w": max(xs) - min(xs), "h": max(ys) - min(ys), "cx": (max(xs) + min(xs)) / 2,
            "cy": (max(ys) + min(ys)) / 2, "xmin": min(xs), "xmax": max(xs), "ymin": min(ys), "ymax": max(ys)}


def aim_for_screen(loc, target, screen_xy=(0.5, 0.5), lens=35.0, sensor=36.0, aspect=16 / 9):
    """Roll-free camera rotation that puts world point `target` exactly on
    screen point `screen_xy` (closed form: pitch from the elevation equation,
    then yaw). screen_xy (0.5, 0.5) equals a plain look-at."""
    fx = lens / sensor
    u = V(((screen_xy[0] - 0.5) / fx, (screen_xy[1] - 0.5) / (fx * aspect), -1.0)).normalized()
    D = (V(target) - V(loc)).normalized()
    # camera = Rz(yaw) @ Rx(alpha); Rx(alpha) u must have z == D.z
    A, B = u.y, u.z
    Rm = math.hypot(A, B)
    phi = math.atan2(B, A)
    s = max(-1.0, min(1.0, D.z / Rm))
    cands = [math.asin(s) - phi, math.pi - math.asin(s) - phi]
    cands = [((a + math.pi) % (2 * math.pi)) - math.pi for a in cands]
    alpha = min(cands, key=lambda a: abs(a - math.pi / 2))
    w = mathutils.Matrix.Rotation(alpha, 3, "X") @ u
    yaw = math.atan2(D.y, D.x) - math.atan2(w.y, w.x)
    return mathutils.Euler((alpha, 0.0, yaw), "XYZ").to_quaternion()


def solve_distance(corners, aim_target, origin_fn, frac, fit="height", screen_xy=(0.5, 0.5), lens=35.0,
                   sensor=36.0, aspect=16 / 9, d_lo=None, d_hi=1e4):
    """Distance d such that the subject (corners) fills `frac` of the frame
    (fit 'height' | 'width') with the camera at origin_fn(d), aimed so that
    aim_target lands on screen_xy. Bisection on the measured projection."""
    key = "h" if fit == "height" else "w"
    c = V(aim_target)
    rad = max((V(p) - c).length for p in corners)
    lo = d_lo if d_lo is not None else rad * 1.05 + 0.01

    def size(d):
        loc = origin_fn(d)
        fr = framing(loc, aim_for_screen(loc, c, screen_xy, lens, sensor, aspect), corners, lens, sensor, aspect)
        return None if fr is None else fr[key]
    s_lo = size(lo)
    if s_lo is not None and s_lo < frac:
        raise ValueError(f"subject cannot fill {frac:.2f} of the frame {fit} at {lens} mm (max {s_lo:.3f} "
                         f"at {lo:.2f} m): use a longer lens or a smaller frac")
    hi = d_hi
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        s = size(mid)
        if s is None or s > frac:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def _keep_linear(obj):
    for data in (obj.animation_data, getattr(obj.data, "animation_data", None)):
        if data and data.action:
            for fc in data.action.fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = "LINEAR"


def _lens_of(cam, lens):
    if lens:
        cam.data.lens = lens
    return cam.data.lens


# ------------------------------------------------------------------- dolly_in


def dolly_in(cam, subject, frames, start, frac=0.6, fit="height", screen_xy=(0.5, 0.5), keep_height=True,
             timing="cruise", ramp=(0.3, 0.3), lens=None):
    """Push in on a static subject and LAND a framing: on the last frame the
    subject's bounding box fills `frac` of the frame `fit` ('height' or
    'width'), its centre held on `screen_xy` every frame (a composed push, not
    a drifting one). The end point lies on the line from `start` toward the
    subject centre (horizontal when keep_height). Returns the plan; each state
    carries "framing" (screen box) for plots and tests."""
    frames = list(frames)
    n = len(frames)
    lens = _lens_of(cam, lens)
    sensor, aspect = cam.data.sensor_width, scene_aspect()
    corners = corners_of(subject)
    C = sum((V(p) for p in corners), V()) / len(corners)
    st = V(start)
    d = C - st
    if keep_height:
        d.z = 0.0
    d.normalize()

    def origin(dist):
        p = C - d * dist
        if keep_height:
            p.z = st.z
        return p
    d_end = solve_distance(corners, C, origin, frac, fit, screen_xy, lens, sensor, aspect)
    end = origin(d_end)
    if (end - C).length >= (st - C).length:
        raise ValueError(f"start is already closer than the solved end distance {d_end:.2f} m (this is a dolly OUT)")
    curve = R._curve(timing, ramp)
    plan = []
    for i, f in enumerate(frames):
        loc = st.lerp(end, curve(i / (n - 1)))
        rot = aim_for_screen(loc, C, screen_xy, lens, sensor, aspect)
        plan.append({"frame": f, "loc": tuple(loc), "rot": rot, "aim": tuple(C),
                     "framing": framing(loc, rot, corners, lens, sensor, aspect)})
    R._bake(cam, plan)
    plan[-1]["solved_distance"] = d_end
    return plan


# ------------------------------------------------------------ truck_alongside


def _path_tangent(path, s, eps=1e-3):
    a, b = V(path.at(max(0.0, s - eps))), V(path.at(min(1.0, s + eps)))
    t = b - a
    t.z = 0.0
    return t.normalized() if t.length > 1e-12 else V((1, 0, 0))


def truck_alongside(cam, path_pts, frames, subject=None, offset=(0.0, 5.0), height=1.2, screen_xy=(0.4, 0.5),
                    timing="cruise", ramp=(0.3, 0.3), heading="path", aim_height=None, lens=None, orient_subject=True):
    """Track a subject moving along path_pts with the camera rigidly attached
    to the subject's travel frame, so the subject keeps EXACTLY the same screen
    position while the world passes behind it (parallax).

    offset: (along, across) metres in the subject's travel frame: along > 0 is
      ahead of the subject, across > 0 is on the subject's RIGHT (a subject
      moving +X is then seen moving left-to-right). (0, 5) = a pure truck.
    height: camera height (absolute z). aim_height: z of the subject point
      held on screen (default: the path point's z).
    screen_xy: where the subject sits on screen; leave lead room on the side
      it travels toward (moving right -> x < 0.5).
    heading 'path' turns the rig with the path tangent (geometric, defined
      even at rest); 'fixed' keeps the start->end direction.
    subject: if given, it is baked along the path (and yawed with the heading
      when orient_subject) with the same timing; the plan holds 'subject_loc'.
    """
    frames = list(frames)
    n = len(frames)
    lens = _lens_of(cam, lens)
    sensor, aspect = cam.data.sensor_width, scene_aspect()
    path = E.ArcLengthPath(E.catmull_rom(path_pts))
    curve = R._curve(timing, ramp)
    fixed_t = V(path.at(1.0)) - V(path.at(0.0))
    fixed_t.z = 0.0
    fixed_t.normalize()
    plan, subj = [], []
    for i, f in enumerate(frames):
        s = curve(i / (n - 1))
        S = V(path.at(s))
        T = _path_tangent(path, s) if heading == "path" else fixed_t
        right = T.cross(V((0, 0, 1)))
        loc = S + T * offset[0] + right * offset[1]
        loc.z = height
        tgt = V((S.x, S.y, S.z if aim_height is None else aim_height))
        rot = aim_for_screen(loc, tgt, screen_xy, lens, sensor, aspect)
        plan.append({"frame": f, "loc": tuple(loc), "rot": rot, "aim": tuple(tgt), "subject_loc": tuple(S),
                     "heading_deg": math.degrees(math.atan2(T.y, T.x))})
        subj.append({"frame": f, "loc": tuple(S),
                     "rot": mathutils.Euler((0, 0, math.atan2(T.y, T.x)), "XYZ") if orient_subject else None})
    R._bake(cam, plan)
    if subject is not None:
        bl.bake(subject, frames, lambda fr: {k: v for k, v in subj[fr - frames[0]].items()
                                             if k != "frame" and v is not None})
    return plan


# -------------------------------------------------------------- closeup_reveal


def dof_limits(focus_m, fstop, lens_mm, coc_mm=0.03):
    """Near/far limits of acceptable focus (thin-lens hyperfocal formulas,
    derived; CoC 0.03 mm is a practice value for a 36 mm-wide sensor)."""
    s = focus_m * 1000.0
    H = lens_mm * lens_mm / (fstop * coc_mm) + lens_mm
    near = s * (H - lens_mm) / (H + s - 2 * lens_mm)
    far = s * (H - lens_mm) / (H - s) if s < H else float("inf")
    return near / 1000.0, far / 1000.0


def closeup_reveal(cam, detail, normal, subject, frames, start_dist=0.45, frac=0.75, fit="height",
                   screen_xy=(0.5, 0.5), end_height=None, lens=50.0, fstop=(2.0, 5.6), timing="min_jerk",
                   focus_point=None, direction="pull", coc_mm=0.03):
    """Open on a macro detail with a shallow depth of field and pull back
    (direction='pull') to the full subject, or push in ('push': the same plan
    reversed). The camera distance is paced on a LOG scale (the image scale
    changes by the same ratio every frame); focus distance follows the focus
    point (default: the detail, on the subject's face) and the f-stop is pulled
    from fstop[0] to fstop[1] on the same progress; both are keyed per frame
    (Cycles reads camera.data.dof). The last frame lands the solved framing:
    the subject fills `frac` of the frame `fit` with its centre on screen_xy.

    detail: world point of the macro detail; normal: outward normal of the
    face it sits on (the camera starts start_dist in front of it).
    Returns the plan with per-frame 'focus_distance', 'fstop', 'dof_near',
    'dof_far' and 'framing'."""
    frames = list(frames)
    n = len(frames)
    lens = _lens_of(cam, lens)
    sensor, aspect = cam.data.sensor_width, scene_aspect()
    corners = corners_of(subject)
    C = sum((V(p) for p in corners), V()) / len(corners)
    nrm = V(normal).normalized()
    det = V(detail)
    P0 = det + nrm * start_dist
    nh = V((nrm.x, nrm.y, 0.0)).normalized()
    z_end = C.z if end_height is None else end_height

    def origin(dist):
        p = C + nh * dist
        p.z = z_end
        return p
    d_end = solve_distance(corners, C, origin, frac, fit, screen_xy, lens, sensor, aspect)
    P1 = origin(d_end)
    q1 = aim_for_screen(P1, C, screen_xy, lens, sensor, aspect)
    aim1 = P1 + (q1 @ V((0, 0, -1))) * (C - P1).length
    d0, d1 = start_dist, (C - P1).length
    curve = R._curve(timing)
    fp = V(focus_point) if focus_point is not None else det
    us = []
    for i in range(n):
        k = curve(i / (n - 1))
        d = math.exp(math.log(d0) + (math.log(d1) - math.log(d0)) * k)
        us.append((d - d0) / (d1 - d0))
    if direction == "push":
        us = us[::-1]
    cam.data.dof.use_dof = True
    plan = []
    for f, u in zip(frames, us):
        loc = P0.lerp(P1, u)
        aim = det.lerp(aim1, u)
        rot = R._aim_quat(loc, aim)
        fwd = rot @ V((0, 0, -1))
        focus = max(0.01, (fp - loc).dot(fwd))
        fs = math.exp(math.log(fstop[0]) + (math.log(fstop[1]) - math.log(fstop[0])) * u)
        near, far = dof_limits(focus, fs, lens, coc_mm)
        cam.data.dof.focus_distance = focus
        cam.data.dof.keyframe_insert("focus_distance", frame=f)
        cam.data.dof.aperture_fstop = fs
        cam.data.dof.keyframe_insert("aperture_fstop", frame=f)
        plan.append({"frame": f, "loc": tuple(loc), "rot": rot, "aim": tuple(aim), "progress": u,
                     "focus_distance": focus, "fstop": fs, "dof_near": near, "dof_far": far,
                     "framing": framing(loc, rot, corners, lens, sensor, aspect)})
    R._bake(cam, plan)
    _keep_linear(cam)
    plan[-1]["solved_distance"] = d_end
    return plan


# ------------------------------------------------------------- chain / handoff


def leg_path(points, frames, aim=None, aim_path=None, aim_dir=None, aim_dist=10.0):
    """A path leg (Catmull-Rom through points). Aim: a fixed point, an aim
    path (same progress), or a fixed view direction aim_dir (aim = pos +
    aim_dir * aim_dist; a truck with no pan)."""
    return {"kind": "path", "points": [tuple(p) for p in points], "frames": int(frames), "aim": aim,
            "aim_path": aim_path, "aim_dir": aim_dir, "aim_dist": aim_dist}


def leg_orbit(center, radius, start_deg, end_deg, frames, height=(0.0, 0.0), radius_end=None,
              aim_offset=(0, 0, 0)):
    """An orbit leg around center (height is added to center z, as in orbit())."""
    return {"kind": "orbit", "center": tuple(center), "radius": radius, "radius_end": radius_end,
            "start_deg": start_deg, "end_deg": end_deg, "height": tuple(height), "frames": int(frames),
            "aim_offset": tuple(aim_offset)}


def _unit(v):
    v = np.asarray(v, float)
    nv = np.linalg.norm(v)
    return v / nv if nv > 1e-12 else v


def _leg_geometry(leg):
    """(length, fn) with fn(s) -> (pos, aim) as numpy arrays for any arc length
    s; outside [0, L] the leg is extended (straight for paths, along the
    circle for orbits) so blends near a join have both sides defined."""
    if leg["kind"] == "path":
        path = E.ArcLengthPath(E.catmull_rom(leg["points"]))
        L = path.length
        p0, p1 = np.array(path.at(0.0)), np.array(path.at(1.0))
        t0 = _unit(np.array(path.at(1e-4)) - p0)
        t1 = _unit(p1 - np.array(path.at(1 - 1e-4)))
        ap = E.ArcLengthPath(E.catmull_rom(leg["aim_path"])) if leg.get("aim_path") else None

        def fn(s):
            if s < 0:
                pos = p0 + t0 * s
            elif s > L:
                pos = p1 + t1 * (s - L)
            else:
                pos = np.array(path.at(s / L))
            if leg.get("aim_dir") is not None:
                aim = pos + _unit(leg["aim_dir"]) * leg["aim_dist"]
            elif ap is not None:
                aim = np.array(ap.at(min(1.0, max(0.0, s / L))))
            else:
                aim = np.array(leg["aim"], float)
            return pos, aim
        return L, fn
    c = np.array(leg["center"], float)
    a0, a1 = math.radians(leg["start_deg"]), math.radians(leg["end_deg"])
    r0 = leg["radius"]
    r1 = leg["radius_end"] if leg["radius_end"] is not None else r0
    h0, h1 = leg["height"]
    A = np.linspace(a0 - (a1 - a0), a1 + (a1 - a0), 6001)
    u = np.clip((A - a0) / (a1 - a0), 0.0, 1.0)
    # radius / height change with a min-jerk SHAPE over the arc: the leg's ends are
    # tangent to the circle, so a straight leg tangent to it joins without a corner
    # (a linear ramp tilted the end tangents 13 deg in the handoff demo: an S-swerve).
    me = u * u * u * (u * (6 * u - 15) + 10)
    r = r0 + (r1 - r0) * me
    h = h0 + (h1 - h0) * me
    P = np.stack([c[0] + r * np.cos(A), c[1] + r * np.sin(A), c[2] + h], axis=1)
    cum = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    cum -= np.interp(a0, A if a1 > a0 else A[::-1], cum if a1 > a0 else cum[::-1])
    L = float(np.interp(a1, A if a1 > a0 else A[::-1], cum if a1 > a0 else cum[::-1]))
    aim = c + np.array(leg["aim_offset"], float)

    def fn(s):
        return np.array([np.interp(s, cum, P[:, k]) for k in range(3)]), aim
    return L, fn


def _rate_blend(ss, J, half, fa, fb):
    """Join fa (before J) to fb (after J) over [J-half, J+half] by blending their
    RATES: f = (1-h) fa + h fb - I(s) + I_tot h, I(s) = int h' (fb - fa) ds,
    h = min_jerk over the window. f equals fa / fb with matching first and
    second derivatives at the window edges, and f' = (1-h) fa' + h fb' +
    I_tot h': when fb - fa is linear (a corner, or an aim that sweeps past
    another) I_tot = 0 and the slope turns MONOTONICALLY. A plain cross-fade
    (1-h) fa + h fb of two curves that cross at J swerves the wrong way first
    (measured 20 Nov 2026: -16 % pan reversal and an outward swerve at the
    handoff join, flagged as CAM-JERK-KICK +-12 frames from the join)."""
    FA = np.array([fa(s) for s in ss])
    FB = np.array([fb(s) for s in ss])
    x = (ss - (J - half)) / (2 * half)
    h = x * x * x * (x * (6 * x - 15) + 10)
    hp = 30 * x * x * (1 - x) ** 2 / (2 * half)
    D = FB - FA
    g = hp[:, None] * D
    I = np.concatenate([np.zeros((1, D.shape[1])), np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(ss)[:, None], axis=0)])
    return (1 - h)[:, None] * FA + h[:, None] * FB - I + I[-1] * h[:, None]


def chain(cam, legs, start_frame=1, ease_in_s=1.0, ease_out_s=1.0, blend_m=None, aim_blend_m=None,
          speed_blend_s=1.0, lens=None, samples=8000):
    """ONE camera move through several legs with continuous position,
    direction and speed (no velocity kick at any join).

    legs: leg_path(...) / leg_orbit(...) dicts, each with its frame count; leg
      k ends exactly on its planned frame (the join, where a cut may go).
    blend_m: half-width (m) of the geometric blend at each join (default 20 %
      of the shorter neighbouring leg): the legs' TANGENTS are blended with a
      min-jerk weight in arc length (_rate_blend), so a corner becomes a
      monotonic turn and a straight-to-circle join gets a curvature ramp
      instead of a step. Legs are extended past their ends for the blend.
    aim_blend_m: same for the aim point (default 1.5 x blend_m): the aim's
      velocity is blended, so a fixed-direction leg handing over to a
      look-at leg pans up to speed without first swinging the other way.
    speed_blend_s: duration of the min-jerk speed change between the legs'
      cruise speeds. ease_in_s / ease_out_s: outer eases (0 = the move carries
      through that end, e.g. it continues across a cut into another shot).
    Returns (plan, info): info has join_frames (first frame of each later
    leg), cruise_speeds_m_s, leg_lengths_m."""
    fps = R.bpy_fps()
    if lens:
        cam.data.lens = lens
    geos = [_leg_geometry(lg) for lg in legs]
    Ls = [g[0] for g in geos]
    S0 = np.concatenate([[0.0], np.cumsum(Ls)])
    J = S0[1:-1]
    b = [blend_m if blend_m else 0.2 * min(Ls[j], Ls[j + 1]) for j in range(len(J))]
    ba = [aim_blend_m if aim_blend_m else 1.5 * bj for bj in b]
    for k in range(len(Ls)):
        used = (max(b[k - 1], ba[k - 1]) if k > 0 else 0) + (max(b[k], ba[k]) if k < len(J) else 0)
        if used > Ls[k]:
            raise ValueError(f"blend windows ({used:.2f} m) longer than leg {k} ({Ls[k]:.2f} m)")

    sg = np.linspace(0.0, S0[-1], samples)
    k_of = np.clip(np.searchsorted(S0, sg, side="right") - 1, 0, len(Ls) - 1)
    PA = [geos[k][1](s - S0[k]) for s, k in zip(sg, k_of)]
    P = np.array([p for p, _ in PA])
    A = np.array([a for _, a in PA])
    for j, Jj in enumerate(J):
        for arr, half, idx in ((P, b[j], 0), (A, ba[j], 1)):
            sel = np.where(np.abs(sg - Jj) < half)[0]
            if len(sel) >= 3:
                arr[sel] = _rate_blend(sg[sel], Jj, half, lambda s: geos[j][1](s - S0[j])[idx],
                                       lambda s: geos[j + 1][1](s - S0[j + 1])[idx])
    cum = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    bounds = np.concatenate([[0.0], np.interp(J, sg, cum), [cum[-1]]])
    Ltrue = np.diff(bounds)

    ns = [lg["frames"] for lg in legs]
    F = int(sum(ns))
    T = F - 1
    tau_j = np.cumsum(ns)[:-1] - 0.5
    K = 64
    tau = np.linspace(0.0, T, T * K + 1)
    e = np.ones_like(tau)
    if ease_in_s > 0:
        e *= np.array([E.min_jerk(t / (ease_in_s * fps)) for t in tau])
    if ease_out_s > 0:
        e *= np.array([E.min_jerk((T - t) / (ease_out_s * fps)) for t in tau])
    hs = 0.5 * speed_blend_s * fps
    m = [np.array([E.min_jerk((t - (tj - hs)) / (2 * hs)) for t in tau]) for tj in tau_j]
    phis = []
    for k in range(len(legs)):
        lo = m[k - 1] if k > 0 else np.ones_like(tau)
        hi = m[k] if k < len(m) else np.zeros_like(tau)
        phis.append(lo - hi)
    edges = np.concatenate([[0.0], tau_j, [T]])
    Mx = np.zeros((len(legs), len(legs)))
    for i in range(len(legs)):
        sel = (tau >= edges[i]) & (tau <= edges[i + 1])
        for k in range(len(legs)):
            Mx[i, k] = np.trapz(e[sel] * phis[k][sel], tau[sel])
    c = np.linalg.solve(Mx, Ltrue)
    if np.any(c <= 0):
        raise ValueError(f"cannot time the legs with positive speeds (solved {c}): give short legs fewer "
                         f"frames or shorten the eases / speed blend")
    v = e * sum(ck * ph for ck, ph in zip(c, phis))
    s_t = np.concatenate([[0.0], np.cumsum(0.5 * (v[1:] + v[:-1]) * np.diff(tau))])
    s_t *= cum[-1] / s_t[-1]
    s_frames = s_t[::K]
    frames = list(range(start_frame, start_frame + F))
    plan = []
    bidx = np.searchsorted(np.cumsum(ns), np.arange(F), side="right")
    for i, f in enumerate(frames):
        pos = tuple(float(np.interp(s_frames[i], cum, P[:, k])) for k in range(3))
        aim = tuple(float(np.interp(s_frames[i], cum, A[:, k])) for k in range(3))
        plan.append({"frame": f, "loc": pos, "rot": R._aim_quat(pos, aim), "aim": aim, "leg": int(bidx[i])})
    R._bake(cam, plan)
    info = {"join_frames": [start_frame + int(x) for x in np.cumsum(ns)[:-1]],
            "cruise_speeds_m_s": [float(x * fps) for x in c], "leg_lengths_m": [float(x) for x in Ltrue],
            "blend_m": b, "aim_blend_m": ba}
    return plan, info


def handoff(cam, leg_a, leg_b, **kw):
    """Shot A's move hands off to shot B's move with continuous position,
    direction and speed: chain() with two legs. Cut at info['join_frames'][0]
    to make two shots whose camera motion matches across the cut."""
    return chain(cam, [leg_a, leg_b], **kw)
