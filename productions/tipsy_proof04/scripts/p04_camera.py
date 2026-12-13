#!/usr/bin/env python3
"""Proof 03/04 camera designer (system Python): keyed path -> per-frame plan + motion statistics.

    python3 p03_camera.py SPEC.json --layout layouts/X/layout.json --out camera/X

SPEC: {"name", "f0": 144, "f1": 311, "smooth": 3.0, "smooth_ang": 2.0,
       "keys": [{"f", "loc": [x,y,z] in H, "vel": [..] H/s (optional)}, ...],
       "heading": [[f, deg] or [f, deg, slope_deg_per_s], ...], "pitch": [...],
       "lens": [[f, mm], ...], "shift_y": [[f, s], ...], "beats": [[fa, fb, label], ...]}
Positions and angles are cubic Hermite through the keys (given tangents, else Catmull-Rom), then a Gaussian
polish (odd-reflected ends keep the end values). A key {"hero": true} snaps to the layout's hero camera
(exact position; heading/pitch keys must then say 0). Clearance is measured to points sampled on every
letter and pier of the layout. Everything here is MEASURED on the plan; renders are re-measured by
conv_metrics.py and camera_qc.
"""
import argparse
import json
import math
import pathlib
import sys

import numpy as np
from scipy.spatial import cKDTree

HERE = pathlib.Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parents[2] / "tipsy_proof02" / "scripts"))
import conv_layout as CL  # noqa: E402
import p02_camera as P2C  # noqa: E402  (hermite, tangents, gauss, minjerk_sched, quat_from)
from starframe.plot import chart  # noqa: E402

FPS = 24.0


def sched(keys, frames):
    """[[f, v] or [f, v, slope per s]] -> Hermite values per frame, constant outside the keys."""
    ks = sorted(keys, key=lambda k: k[0])
    t = np.array([k[0] for k in ks], float)
    v = np.array([[k[1]] for k in ks], float)
    if len(ks) == 1:
        return np.full(len(frames), v[0, 0])
    tg = P2C.tangents(t, v, [None if len(k) < 3 else np.array([k[2]]) for k in ks])
    ff = np.clip(frames.astype(float), t[0], t[-1])
    return P2C.hermite(t, v, tg, ff)[:, 0]


def plan_from_spec(S, lay):
    H = lay["H"]
    f0, f1 = int(S["f0"]), int(S["f1"])
    frames = np.arange(f0, f1 + 1)
    keys = sorted(S["keys"], key=lambda k: k["f"])
    hero = np.array(lay["hero"]["loc"])
    kt = np.array([k["f"] for k in keys], float)
    kp = np.array([hero if k.get("hero") else np.array(k["loc"]) * H for k in keys], float)
    vp = P2C.tangents(kt, kp, [None if k.get("vel") is None else np.array(k["vel"]) * H for k in keys])
    loc = P2C.hermite(kt, kp, vp, np.clip(frames.astype(float), kt[0], kt[-1]))
    loc = P2C.gauss(loc, float(S.get("smooth", 3.0)))
    heading = np.radians(sched(S["heading"], frames))
    pitch = np.radians(sched(S["pitch"], frames))
    heading = P2C.gauss(heading, float(S.get("smooth_ang", 2.0)))
    pitch = P2C.gauss(pitch, float(S.get("smooth_ang", 2.0)))
    lens = P2C.minjerk_sched(S.get("lens", [[f0, lay["hero"]["lens"]]]), frames)
    shift = P2C.minjerk_sched(S.get("shift_y", [[f0, lay["hero"]["shift_y"]]]), frames)
    return frames, loc, heading, pitch, lens, shift


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec")
    ap.add_argument("--layout", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    S = json.load(open(a.spec))
    lay = json.load(open(a.layout))
    H = lay["H"]
    frames, loc, heading, pitch, lens, shift = plan_from_spec(S, lay)
    f0, f1 = int(frames[0]), int(frames[-1])
    pts = CL.sample_points(lay)
    tree = cKDTree(pts)
    clear, _ = tree.query(loc)
    if lay.get("env"):
        import chamber
        clear = np.minimum(clear, chamber.clearance(loc, lay["env"], lay.get("env_info", {}).get("floor_z")))
    else:
        clear = np.minimum(clear, loc[:, 2] - lay["floor_z"])
    fwd = np.stack([np.sin(heading) * np.cos(pitch), np.cos(heading) * np.cos(pitch), np.sin(pitch)], 1)
    plan = {"name": S.get("name"), "H": H, "spec": str(pathlib.Path(a.spec).resolve()),
            "layout": str(pathlib.Path(a.layout).resolve()), "frames": []}
    for i, f in enumerate(frames):
        plan["frames"].append({"f": int(f), "loc": [round(float(x), 5) for x in loc[i]],
                               "quat": [round(x, 9) for x in P2C.quat_from(heading[i], pitch[i])],
                               "lens": round(float(lens[i]), 4), "shift_y": round(float(shift[i]), 5),
                               "heading_deg": round(math.degrees(heading[i]), 5),
                               "pitch_deg": round(math.degrees(pitch[i]), 5),
                               "clearance_m": round(float(clear[i]), 3)})
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    json.dump(plan, open(out / "camera_plan.json", "w"), indent=0)

    v = np.gradient(loc, axis=0) * FPS
    acc = np.gradient(v, axis=0) * FPS
    jerk = np.gradient(acc, axis=0) * FPS
    sp, ac, jk = (np.linalg.norm(x, axis=1) for x in (v, acc, jerk))
    cosang = np.clip((fwd[1:] * fwd[:-1]).sum(1), -1, 1)
    w = np.degrees(np.arccos(cosang)) * FPS
    w = np.concatenate([[w[0]], 0.5 * (w[1:] + w[:-1]), [w[-1]]])
    wa = np.gradient(w) * FPS
    hero = np.array(lay["hero"]["loc"])
    dhero = np.linalg.norm(loc - hero, axis=1)
    st = {"name": S.get("name"), "H_m": H, "beats": []}
    for fa, fb, lab in S.get("beats", [[f0, f1, "all"]]):
        m = (frames >= fa) & (frames <= fb)
        st["beats"].append({"beat": lab, "frames": [fa, fb],
                            "speed_H_s": [round(float(sp[m].min() / H), 3), round(float(sp[m].max() / H), 3)],
                            "accel_max_H_s2": round(float(ac[m].max() / H), 3),
                            "jerk_max_H_s3": round(float(jk[m].max() / H), 3),
                            "view_ang_vel_max_dps": round(float(w[m].max()), 2),
                            "view_ang_acc_max_dps2": round(float(np.abs(wa[m]).max()), 1),
                            "heading_deg": [round(float(np.degrees(heading[m]).min()), 1),
                                            round(float(np.degrees(heading[m]).max()), 1)],
                            "pitch_deg": [round(float(np.degrees(pitch[m]).min()), 1),
                                          round(float(np.degrees(pitch[m]).max()), 1)],
                            "height_H": [round(float(loc[m, 2].min() / H), 2), round(float(loc[m, 2].max() / H), 2)],
                            "clearance_min_H": round(float(clear[m].min() / H), 3)})
    arrive = next((int(f) for f, d in zip(frames, dhero) if d < 0.001 * H and np.all(dhero[frames >= f] < 0.001 * H)), None)
    st["totals"] = {"path_length_H": round(float(np.linalg.norm(np.diff(loc, axis=0), axis=1).sum() / H), 2),
                    "speed_max_H_s": round(float(sp.max() / H), 3), "accel_max_H_s2": round(float(ac.max() / H), 3),
                    "view_ang_vel_max_dps": round(float(w.max()), 2), "view_ang_vel_max_frame": int(frames[w.argmax()]),
                    "view_ang_acc_max_dps2": round(float(np.abs(wa).max()), 1),
                    "heading_total_turn_deg": round(float(np.abs(np.diff(np.degrees(heading))).sum()), 1),
                    "clearance_min_H": round(float(clear.min() / H), 3), "clearance_min_frame": int(frames[clear.argmin()]),
                    "inside_or_touching_frames": [int(f) for f, c in zip(frames, clear) if c <= 0.05 * H],
                    "at_hero_within_0.02m_from_frame": arrive,
                    "lens_mm": [round(float(lens.min()), 2), round(float(lens.max()), 2)]}
    json.dump(st, open(out / "camera_stats.json", "w"), indent=1)
    fl_ = frames.tolist()
    chart(str(out / "motion.png"), [
        ("speed (H/s)", fl_, (sp / H).tolist()),
        ("acceleration (H/s^2)", fl_, (ac / H).tolist()),
        ("view angular velocity (deg/s)", fl_, w.tolist()),
        ("view angular acceleration (deg/s^2)", fl_, wa.tolist()),
        ("heading (deg)", fl_, np.degrees(heading).tolist()),
        ("pitch (deg)", fl_, np.degrees(pitch).tolist()),
        ("height (H)", fl_, (loc[:, 2] / H).tolist()),
        ("distance to the hero viewpoint (H)", fl_, (dhero / H).tolist()),
        ("clearance to nearest letter/architecture/floor (H)", fl_, (clear / H).tolist())],
        title=f"Proof 04 camera plan {S.get('name')}: MEASURED on the plan", marks=sorted({b[0] for b in S.get("beats", [])}),
        row_h=110)
    print(json.dumps(st["totals"]))
    for b in st["beats"]:
        print(json.dumps(b))


if __name__ == "__main__":
    main()
