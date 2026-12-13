"""Deterministic motion analysis on exported plan data (numpy only).

Input is the track JSON written by `starframe.bl.export_track` (or any dict of
the same shape):

    {"fps": 24, "resolution": [w, h], "frames": [f0, f1, ...],
     "objects": {"Camera": {"type": "CAMERA", "matrix": [[16 floats] per frame],
                            "lens": [...], "sensor_width": [...]},
                 "Hero":   {"type": "MESH", "matrix": [...],
                            "screen": [[x, y, depth] per frame]}}}

Matrices are row-major 4x4 world matrices (Blender `matrix_world`).
All results are plain floats so they serialise to JSON.

Why plan data, not pixels: measured on the STARBOY project, critics guessed
causes that the plan numbers disproved (see lessons). Pixels are checked by
`media.py`; this module checks what the scene actually told the camera and
objects to do.
"""
import json
import math

import numpy as np


def load_track(path):
    with open(path) as f:
        return json.load(f)


def _mats(obj):
    return np.array(obj["matrix"], dtype=float).reshape(-1, 4, 4)


def derivatives(P, fps):
    """Velocity, acceleration, jerk of an (N, k) series by central differences.
    Units: per second, per second^2, per second^3."""
    P = np.asarray(P, dtype=float)
    if P.ndim == 1:
        P = P[:, None]
    dt = 1.0 / fps
    V = np.gradient(P, dt, axis=0)
    A = np.gradient(V, dt, axis=0)
    J = np.gradient(A, dt, axis=0)
    return V, A, J


def robust_spikes(x, k=6.0, floor=1e-9):
    """Indices where |x - median| > k * MAD (median absolute deviation).
    Used to find kicks in jerk / angular acceleration that read as bumps."""
    x = np.asarray(x, dtype=float)
    med = np.median(x)
    mad = np.median(np.abs(x - med))
    thr = k * max(mad * 1.4826, floor)
    return [int(i) for i in np.where(np.abs(x - med) > thr)[0]], float(thr)


def local_spikes(x, k=3.0, gap=2, floor_frac=0.08, skip_ends=2):
    """Isolated kicks: x[i] exceeds k times BOTH neighbours `gap` frames away
    (gap=2: a key-induced jump is 1-2 frames wide after central differences;
    gap=3 falsely flagged smooth 14-frame oscillations, 20 Nov 2026)
    (and floor_frac of the series max). Smooth ramps have similar neighbours
    and never trigger; a velocity jump from a bad key or an uneven path point
    shows up as a one- or two-frame spike in acceleration / jerk."""
    x = np.abs(np.asarray(x, dtype=float))
    n = len(x)
    if n == 0:
        return [], 0.0
    floor = floor_frac * float(x.max())
    out = []
    for i in range(skip_ends, n - skip_ends):
        a = x[max(0, i - gap)]
        b = x[min(n - 1, i + gap)]
        if x[i] > floor and x[i] > k * max(a, b, 1e-12):
            out.append(i)
    return out, floor


def camera_metrics(track, cam_name=None):
    """Kinematics of a camera: speed, acceleration, jerk, angular speed of the
    view direction, roll (horizon tilt), horizontal FOV and the time an object
    at the frame centre would take to cross the frame width ("crossing time",
    the quantity behind panning-judder rules of thumb)."""
    objs = track["objects"]
    if cam_name is None:
        cam_name = next(k for k, v in objs.items() if v.get("type") == "CAMERA")
    cam = objs[cam_name]
    fps = float(track["fps"])
    M = _mats(cam)
    pos = M[:, :3, 3]
    fwd = -M[:, :3, 2]
    fwd /= np.linalg.norm(fwd, axis=1, keepdims=True)
    up = M[:, :3, 1]
    V, A, J = derivatives(pos, fps)
    speed = np.linalg.norm(V, axis=1)
    accel = np.linalg.norm(A, axis=1)
    jerk = np.linalg.norm(J, axis=1)

    # angular speed of the view direction (deg/s)
    dots = np.clip(np.sum(fwd[1:] * fwd[:-1], axis=1), -1, 1)
    ang = np.degrees(np.arccos(dots)) * fps
    ang = np.concatenate([[ang[0] if len(ang) else 0.0], ang])
    ang_acc = np.gradient(ang, 1.0 / fps)

    # roll: angle between camera up and the plane containing world Z and fwd
    world_z = np.array([0, 0, 1.0])
    roll = []
    for f_, u_ in zip(fwd, up):
        right_ref = np.cross(f_, world_z)
        if np.linalg.norm(right_ref) < 1e-6:  # looking straight up/down
            roll.append(float("nan"))
            continue
        right_ref /= np.linalg.norm(right_ref)
        up_ref = np.cross(right_ref, f_)
        r = math.degrees(math.atan2(np.dot(u_, right_ref), np.dot(u_, up_ref)))
        roll.append(-r)
    roll = np.array(roll)

    lens = np.array(cam.get("lens", [50.0] * len(M)), dtype=float)
    sensor = np.array(cam.get("sensor_width", [36.0] * len(M)), dtype=float)
    hfov = np.degrees(2 * np.arctan(sensor / (2 * lens)))
    with np.errstate(divide="ignore"):
        crossing = np.where(ang > 1e-6, hfov / np.maximum(ang, 1e-9), np.inf)

    jerk_spikes, jerk_thr = local_spikes(jerk)
    angacc_spikes, angacc_thr = local_spikes(ang_acc)
    accel_spikes, _ = local_spikes(accel)
    return {
        "camera": cam_name,
        "fps": fps,
        "frames": track["frames"],
        "position": pos.tolist(),
        "speed": speed.tolist(),
        "accel": accel.tolist(),
        "jerk": jerk.tolist(),
        "ang_speed_deg_s": ang.tolist(),
        "roll_deg": [None if math.isnan(r) else float(r) for r in roll],
        "hfov_deg": hfov.tolist(),
        "crossing_time_s": [None if math.isinf(c) else float(c) for c in crossing],
        "summary": {
            "path_length": float(np.sum(np.linalg.norm(np.diff(pos, axis=0), axis=1))) if len(pos) > 1 else 0.0,
            "max_speed": float(speed.max()),
            "max_accel": float(accel.max()),
            "max_jerk": float(jerk.max()),
            "jerk_spike_frames": [track["frames"][i] for i in jerk_spikes],
            "jerk_spike_threshold": jerk_thr,
            "accel_spike_frames": [track["frames"][i] for i in accel_spikes],
            "max_ang_speed_deg_s": float(ang.max()),
            "ang_acc_spike_frames": [track["frames"][i] for i in angacc_spikes],
            "max_abs_roll_deg": float(np.nanmax(np.abs(roll))) if np.any(~np.isnan(roll)) else None,
            "min_crossing_time_s": float(np.min(crossing)) if np.isfinite(crossing).any() else None,
            "start_speed": float(speed[0]),
            "end_speed": float(speed[-1]),
        },
    }


def object_metrics(track, name, target_matrix=None, support_z=None, still_speed=0.02, hover_tol=0.01):
    """Kinematics of one object, plus three checks that caught real failures:

    - final_pose_error: distance / angle of the last frame from target_matrix
      (logo lock-ups must land exactly; STARBOY measured 6e-14 on the neck).
    - hover_frames: frames where the object is still (speed < still_speed)
      but its lowest point sits above support_z by more than hover_tol
      ("the formed symbols hover", STARBOY Formation Proof O-list).
    - overshoot / settle frame along the travel direction.
    """
    obj = track["objects"][name]
    fps = float(track["fps"])
    M = _mats(obj)
    pos = M[:, :3, 3]
    V, A, J = derivatives(pos, fps)
    speed = np.linalg.norm(V, axis=1)
    out = {
        "object": name,
        "speed": speed.tolist(),
        "accel": np.linalg.norm(A, axis=1).tolist(),
        "jerk": np.linalg.norm(J, axis=1).tolist(),
        "summary": {
            "max_speed": float(speed.max()),
            "max_accel": float(np.linalg.norm(A, axis=1).max()),
            "end_speed": float(speed[-1]),
        },
    }
    # progress along start->end line: overshoot and settle
    d = pos[-1] - pos[0]
    L = float(np.linalg.norm(d))
    if L > 1e-9:
        prog = (pos - pos[0]) @ d / (L * L)
        out["progress"] = prog.tolist()
        out["summary"]["overshoot_frac"] = float(max(0.0, prog.max() - 1.0))
        within = np.abs(prog - 1.0) <= 0.01
        settle_i = len(prog)
        for i in range(len(prog) - 1, -1, -1):
            if not within[i]:
                break
            settle_i = i
        out["summary"]["settle_frame"] = track["frames"][settle_i] if settle_i < len(prog) else None
    if target_matrix is not None:
        T = np.array(target_matrix, dtype=float).reshape(4, 4)
        last = M[-1]
        out["summary"]["final_pos_error"] = float(np.linalg.norm(last[:3, 3] - T[:3, 3]))
        Ra = last[:3, :3] / np.linalg.norm(last[:3, :3], axis=0)
        Rb = T[:3, :3] / np.linalg.norm(T[:3, :3], axis=0)
        c = (np.trace(Ra.T @ Rb) - 1) / 2
        out["summary"]["final_rot_error_deg"] = float(np.degrees(np.arccos(np.clip(c, -1, 1))))
    if support_z is not None and "min_z" in obj:
        mz = np.array(obj["min_z"], dtype=float)
        hover = [track["frames"][i] for i in range(len(mz))
                 if speed[i] < still_speed and mz[i] - support_z > hover_tol]
        out["summary"]["hover_frames"] = hover
    return out


def screen_metrics(track, name, safe=0.9):
    """Screen-space behaviour of an object's projected centre.

    screen = [x, y, depth] with x, y in 0..1 (Blender world_to_camera_view).
    Reports screen speed in % of frame width per second (cinematic-ident's
    hold norm: drift under 0.5 %W/s), frames outside the frame, and frames
    outside the centred `safe` box (0.9 = title-safe 90 %).
    """
    obj = track["objects"][name]
    fps = float(track["fps"])
    w, h = track["resolution"]
    S = np.array(obj["screen"], dtype=float)
    xy = S[:, :2].copy()
    xy[:, 1] *= h / w  # equal units: fractions of frame WIDTH
    V, _, _ = derivatives(xy, fps)
    spd = np.linalg.norm(V, axis=1) * 100.0
    lo, hi = (1 - safe) / 2, 1 - (1 - safe) / 2
    outside = [track["frames"][i] for i, (x, y, z) in enumerate(S) if not (0 <= x <= 1 and 0 <= y <= 1) or z <= 0]
    unsafe = [track["frames"][i] for i, (x, y, z) in enumerate(S) if not (lo <= x <= hi and lo <= y <= hi)]
    return {
        "object": name,
        "screen_speed_pctW_s": spd.tolist(),
        "summary": {
            "max_screen_speed_pctW_s": float(spd.max()),
            "frames_outside_frame": outside,
            "frames_outside_safe": unsafe,
            "start_xy": S[0, :2].tolist(),
            "end_xy": S[-1, :2].tolist(),
        },
    }


def horizon_screen_y(track, cam_name=None, ground_z=0.0, distance=1e4):
    """Screen height (0 bottom .. 1 top) of the horizon at the frame centre, per
    frame. For horizon-to-cloud ascents: the horizon's travel on screen is the
    thing the audience reads, so it must move smoothly and monotonically."""
    objs = track["objects"]
    if cam_name is None:
        cam_name = next(k for k, v in objs.items() if v.get("type") == "CAMERA")
    cam = objs[cam_name]
    M = _mats(cam)
    lens = np.array(cam.get("lens", [50.0] * len(M)), dtype=float)
    sensor = np.array(cam.get("sensor_width", [36.0] * len(M)), dtype=float)
    w, h = track["resolution"]
    ys = []
    for i, m in enumerate(M):
        pos = m[:3, 3]
        fwd = -m[:3, 2]
        horiz = np.array([fwd[0], fwd[1], 0.0])
        if np.linalg.norm(horiz) < 1e-9:
            ys.append(None)
            continue
        horiz /= np.linalg.norm(horiz)
        p = pos + horiz * distance
        p[2] = ground_z
        inv = np.linalg.inv(m)
        pc = inv @ np.append(p, 1.0)
        if pc[2] >= 0:
            ys.append(None)
            continue
        # sensor fit AUTO/HORIZONTAL for landscape frames
        fy = lens[i] / (sensor[i] * h / w)
        ys.append(float(0.5 + fy * (pc[1] / -pc[2])))
    return ys


def clearance(points_a, points_b):
    """Minimum distance between two point clouds per frame.
    points_x: list over frames of (n, 3) arrays. Uses scipy if available."""
    try:
        from scipy.spatial import cKDTree
    except Exception:  # pragma: no cover - Blender python has no scipy
        cKDTree = None
    out = []
    for A, B in zip(points_a, points_b):
        A = np.asarray(A, dtype=float)
        B = np.asarray(B, dtype=float)
        if cKDTree is not None:
            d, _ = cKDTree(B).query(A)
            out.append(float(d.min()))
        else:
            dd = np.sqrt(((A[:, None, :] - B[None, :, :]) ** 2).sum(-1))
            out.append(float(dd.min()))
    return out
