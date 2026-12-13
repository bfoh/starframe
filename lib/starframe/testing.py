"""Synthetic track.json builders for unit tests (pure numpy, no Blender).

make_track(fps, cameras={name: {"pos": [...], "aim": [...], "lens": 35}},
           objects={name: {"pos": [...], "min_z": [...]}}, resolution=(1920, 1080))
writes the same structure bl.export_track writes, so the QC scripts can be
tested on motions with KNOWN defects (kicks, roll, fast pans, hover).
Camera matrices follow Blender's convention: the camera looks down its local
-Z with +Y up; screen positions use the same pinhole model as
world_to_camera_view (horizontal sensor fit).
"""
import json

import numpy as np


def look_at(pos, aim, roll_deg=0.0):
    pos, aim = np.asarray(pos, float), np.asarray(aim, float)
    f = aim - pos
    f /= np.linalg.norm(f)
    z = -f
    x = np.cross(np.array([0.0, 0.0, 1.0]), z)
    if np.linalg.norm(x) < 1e-9:
        x = np.array([1.0, 0.0, 0.0])
    x /= np.linalg.norm(x)
    y = np.cross(z, x)
    if roll_deg:
        r = np.radians(roll_deg)
        x, y = np.cos(r) * x + np.sin(r) * y, -np.sin(r) * x + np.cos(r) * y
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, z, pos
    return M


def project(M, p, lens, sensor, res):
    pc = np.linalg.inv(M) @ np.append(np.asarray(p, float), 1.0)
    if pc[2] >= 0:
        return [0.5, 0.5, -1.0]
    w, h = res
    fx = lens / sensor
    return [float(0.5 + fx * pc[0] / -pc[2]), float(0.5 + fx * (w / h) * pc[1] / -pc[2]), float(-pc[2])]


def make_track(path, fps=24.0, cameras=None, objects=None, resolution=(1920, 1080), extra=None, rolls=None):
    cameras, objects = cameras or {}, objects or {}
    n = len(next(iter(cameras.values() or objects.values()))["pos"])
    frames = list(range(1, n + 1))
    data = {"fps": fps, "resolution": list(resolution), "frames": frames, "blender": "synthetic", "objects": {}}
    cam_M = {}
    for name, c in cameras.items():
        lens = c.get("lens", 35.0)
        Ms = [look_at(c["pos"][i], c["aim"][i], (rolls or {}).get(name, [0] * n)[i]) for i in range(n)]
        cam_M[name] = (Ms, lens)
        data["objects"][name] = {"type": "CAMERA", "matrix": [M.ravel().tolist() for M in Ms],
                                 "lens": [lens] * n, "sensor_width": [36.0] * n}
    first_cam = next(iter(cam_M.values()), None)
    for name, o in objects.items():
        P = np.asarray(o["pos"], float)
        Ms = []
        for p in P:
            M = np.eye(4)
            M[:3, 3] = p
            Ms.append(M.ravel().tolist())
        rec = {"type": "MESH", "matrix": Ms, "center": P.tolist(),
               "min_z": o.get("min_z", (P[:, 2] - 0.1).tolist())}
        if first_cam:
            rec["screen"] = [project(first_cam[0][i], P[i], first_cam[1], 36.0, resolution) for i in range(n)]
        data["objects"][name] = rec
    if extra:
        data["extra"] = extra
    with open(path, "w") as f:
        json.dump(data, f)
    return path
