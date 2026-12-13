#!/usr/bin/env python3
"""Quick comparison of camera plans (MEASURED from the plan, before any render):
peak view angular speed and CAM-ANG-KICK (via plan_ang_check maths), front-distance log-rate peak, first frame
with all five letters in frame, word width after that, and per-beat view angular speed.

    python3 eval_path.py camera/v5/camera_plan.json camera/v6/camera_plan.json ...
"""
import json, math, pathlib, sys
import numpy as np
ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "lib" / "starframe").is_dir())
sys.path.insert(0, str(ROOT / "lib"))
from starframe.motion import local_spikes  # noqa: E402


def fwd(q):
    w, x, y, z = q
    return np.array([-(2 * (x * z + w * y)), -(2 * (y * z - w * x)), -(1 - 2 * (x * x + y * y))])


for p in sys.argv[1:]:
    fr = json.load(open(p))["frames"]
    F = np.array([fwd(r["quat"]) for r in fr]); F /= np.linalg.norm(F, axis=1)[:, None]
    ang = np.degrees(np.arccos(np.clip(np.sum(F[1:] * F[:-1], 1), -1, 1))) * 24
    ang = np.concatenate([[ang[0]], ang]); acc = np.gradient(ang, 1 / 24); sp, thr = local_spikes(acc)
    fs = [r["f"] for r in fr]
    y = np.array([abs(r["loc"][1]) / 20.0 for r in fr]); lr = np.diff(np.log(y)) * 24
    allin = [r["f"] for r in fr if len(r["framing"]["letters_fully_in_frame"]) == 5]
    ww = {r["f"]: r["framing"]["word_width_frac"] for r in fr}
    beats = [(144, 172), (173, 203), (204, 239), (240, 271), (272, 311)]
    bv = [round(float(max(ang[fs.index(a):fs.index(b) + 1])), 1) for a, b in beats]
    rec = [i for i, f in enumerate(fs) if 266 <= f <= 278]
    a0 = allin[0] if allin else None
    print(pathlib.Path(p).parent.name, "| peak ang %.1f deg/s at f%d" % (ang.max(), fs[int(ang.argmax())]), "| beats", bv,
          "| kicks", [fs[i] for i in sp], "| rec-window ang %.1f acc %.1f" % (max(ang[rec]), max(abs(acc[rec]))),
          "| front log-rate peak %.2f at f%d" % (lr.max(), fs[int(lr.argmax())]),
          "| all-in f%s" % a0, "| width", {f: round(ww[f], 3) for f in (a0, a0 + 4, a0 + 8, 311)} if a0 else "",
          "| shrink after all-in %.1f %%" % (100 * (1 - ww[311] / ww[a0])) if a0 else "")
