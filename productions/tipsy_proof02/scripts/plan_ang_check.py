#!/usr/bin/env python3
"""Run camera_qc's angular checks on a camera_plan.json BEFORE rendering (same maths as starframe.motion).

    python3 plan_ang_check.py CAMERA_PLAN.json

Prints the peak view angular speed, the CAM-ANG-KICK spike frames (starframe.motion.local_spikes on the
angular acceleration) and the jerk/accel spike frames of the position, so a path can be fixed before Blender runs.
"""
import json
import pathlib
import sys

import numpy as np

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "lib" / "starframe").is_dir())
sys.path.insert(0, str(ROOT / "lib"))
from starframe.motion import local_spikes  # noqa: E402


def fwd(q):
    w, x, y, z = q
    return np.array([-(2 * (x * z + w * y)), -(2 * (y * z - w * x)), -(1 - 2 * (x * x + y * y))])


def main():
    d = json.load(open(sys.argv[1]))["frames"]
    fps = 24.0
    F = np.array([fwd(r["quat"]) for r in d])
    F /= np.linalg.norm(F, axis=1)[:, None]
    dots = np.clip(np.sum(F[1:] * F[:-1], 1), -1, 1)
    ang = np.degrees(np.arccos(dots)) * fps
    ang = np.concatenate([[ang[0]], ang])
    ang_acc = np.gradient(ang, 1 / fps)
    sp, thr = local_spikes(ang_acc)
    P = np.array([r["loc"] for r in d])
    V = np.gradient(P, 1 / fps, axis=0); A = np.gradient(V, 1 / fps, axis=0); J = np.gradient(A, 1 / fps, axis=0)
    js, _ = local_spikes(np.linalg.norm(J, axis=1)); acs, _ = local_spikes(np.linalg.norm(A, axis=1))
    fr = [r["f"] for r in d]
    print("max view ang speed %.2f deg/s at f%d" % (ang.max(), fr[int(ang.argmax())]))
    print("CAM-ANG-KICK frames:", [fr[i] for i in sp], "threshold", thr)
    print("jerk spikes:", [fr[i] for i in js], " accel spikes:", [fr[i] for i in acs])


if __name__ == "__main__":
    main()
