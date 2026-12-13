#!/usr/bin/env python3
"""Proof 02 camera designer: keyed spline -> per-frame camera plan + motion statistics. System Python.

    python3 p02_camera.py SPEC.json --letters LETTERS_WORLD.json --out OUT_DIR

SPEC (all positions in cap heights H, frames global, 24 fps):
  {"name": "v1", "H": 20.0, "f0": 144, "f1": 311, "smooth": 3.0, "smooth_ang": 2.0,
   "keys": [{"f": 144, "loc": [x,y,z], "aim": [x,y,z], "vel": [vx,vy,vz] (H/s, optional),
             "aim_vel": [...] (optional)}, ...],
   "heading": [[f, deg], ...], "pitch": [[f, deg], ...]   (optional: designed view schedules; when
        given they replace the aim keys, so angular velocity is designed directly; heading is measured
        from +Y toward +X, pitch up positive),
   "lens": [[f, mm], ...], "shift_y": [[f, s], ...], "front_light": [[f, k], ...],
   "recognition": [f_lo, f_hi], "beats": [[f_a, f_b, "label"], ...]}

Position and aim are cubic Hermite splines in time through the keys (tangents given, or non-uniform
Catmull-Rom), then a Gaussian polish (sigma `smooth` frames, odd-reflected ends) that removes the
curvature steps at the keys. The view is level (roll 0) and aims at the aim point; heading and
pitch are polished again (sigma `smooth_ang`). Lens, shift and front-light schedules blend between
their keys with min-jerk steps (zero slope at each key, never a jump).

Writes OUT_DIR/camera_plan.json (frames: f, loc m, quat w,x,y,z, lens, shift_y, focus_m, front_light),
OUT_DIR/camera_stats.json (per beat: speed, acceleration, jerk, heading/pitch rate, view angular
velocity and acceleration, clearance to the letters, word-distance log rate) and OUT_DIR/motion.png.
Everything is MEASURED on the plan itself; the rendered camera is re-measured by camera_qc.
"""
import argparse
import json
import math
import pathlib
import sys

import numpy as np

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
from starframe.plot import chart  # noqa: E402

FPS = 24.0


def hermite(keys_t, keys_p, keys_v, t):
    """Cubic Hermite through (t_k, p_k) with tangents v_k (units per frame)."""
    out = np.zeros((len(t), keys_p.shape[1]))
    for i, tt in enumerate(t):
        k = int(np.clip(np.searchsorted(keys_t, tt, side="right") - 1, 0, len(keys_t) - 2))
        t0, t1 = keys_t[k], keys_t[k + 1]
        h = t1 - t0
        s = (tt - t0) / h
        h00 = 2 * s**3 - 3 * s**2 + 1
        h10 = s**3 - 2 * s**2 + s
        h01 = -2 * s**3 + 3 * s**2
        h11 = s**3 - s**2
        out[i] = h00 * keys_p[k] + h10 * h * keys_v[k] + h01 * keys_p[k + 1] + h11 * h * keys_v[k + 1]
    return out


def tangents(kt, kp, given):
    v = np.zeros_like(kp)
    n = len(kt)
    for k in range(n):
        if given[k] is not None:
            v[k] = np.array(given[k], float) / FPS          # H/s -> H/frame
        elif k == 0:
            v[k] = (kp[1] - kp[0]) / (kt[1] - kt[0])
        elif k == n - 1:
            v[k] = (kp[-1] - kp[-2]) / (kt[-1] - kt[-2])
        else:
            v[k] = (kp[k + 1] - kp[k - 1]) / (kt[k + 1] - kt[k - 1])
    return v


def gauss(x, sigma):
    """Gaussian smoothing along axis 0 with odd reflection at the ends (keeps end values/slopes)."""
    if sigma <= 0:
        return x
    r = int(math.ceil(4 * sigma))
    w = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2)
    w /= w.sum()
    x2 = x if x.ndim == 2 else x[:, None]
    pre = 2 * x2[0] - x2[1:r + 1][::-1]
    post = 2 * x2[-1] - x2[-r - 1:-1][::-1]
    xp = np.vstack([pre, x2, post])
    y = np.stack([np.convolve(xp[:, j], w, mode="valid") for j in range(x2.shape[1])], 1)
    return y if x.ndim == 2 else y[:, 0]


def minjerk_sched(keys, frames):
    keys = sorted(keys)
    out = []
    for f in frames:
        if f <= keys[0][0]:
            out.append(keys[0][1]); continue
        if f >= keys[-1][0]:
            out.append(keys[-1][1]); continue
        for (fa, va), (fb, vb) in zip(keys, keys[1:]):
            if fa <= f <= fb:
                s = (f - fa) / (fb - fa)
                s = 10 * s**3 - 15 * s**4 + 6 * s**5
                out.append(va + (vb - va) * s)
                break
    return np.array(out, float)


def quat_from(heading, pitch):
    """Blender camera quaternion (w,x,y,z) for a level view: heading measured from +Y toward +X
    (rad), pitch up positive. Euler XYZ = (pi/2 + pitch, 0, -heading)."""
    a = math.pi / 2 + pitch
    g = -heading
    c1, s1 = math.cos(g / 2), math.sin(g / 2)
    c2, s2 = math.cos(a / 2), math.sin(a / 2)
    return [c1 * c2, c1 * s2, s1 * s2, s1 * c2]


def point_poly_dist(px, pz, poly):
    """Distance from (px, pz) to a closed polyline, and inside flag (even-odd)."""
    P = np.asarray(poly)
    A = P
    B = np.roll(P, -1, 0)
    AB = B - A
    t = np.clip(((px - A[:, 0]) * AB[:, 0] + (pz - A[:, 1]) * AB[:, 1]) / np.maximum((AB**2).sum(1), 1e-12), 0, 1)
    d = np.hypot(A[:, 0] + AB[:, 0] * t - px, A[:, 1] + AB[:, 1] * t - pz).min()
    inside = False
    for (x0, z0), (x1, z1) in zip(A, B):
        if (z0 > pz) != (z1 > pz) and px < x0 + (pz - z0) * (x1 - x0) / (z1 - z0):
            inside = not inside
    return d, inside


def clearance(loc, letters):
    """Distance (m) from a point to the nearest letter solid (extruded outline, y in [0, depth])."""
    best, who = 1e9, None
    depth = letters["depth_m"]
    for n in letters["names"]:
        polys = [[(p[0], p[2]) for p in poly] for poly in letters["outlines"][n]]
        dmin, ins = 1e9, False
        for poly in polys:
            d, i = point_poly_dist(loc[0], loc[2], poly)
            dmin = min(dmin, d)
            ins ^= i
        dxz = 0.0 if ins else dmin
        dy = max(0.0, -loc[1], loc[1] - depth)
        if ins and dy == 0.0:
            return 0.0, n
        dd = math.hypot(dxz, dy) if not (ins and dy > 0) else dy
        if dd < best:
            best, who = dd, n
    return best, who


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--letters", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    S = json.load(open(a.spec))
    L = json.load(open(a.letters))
    H = float(S.get("H", 20.0))
    f0, f1 = int(S["f0"]), int(S["f1"])
    frames = np.arange(f0, f1 + 1)
    keys = sorted(S["keys"], key=lambda k: k["f"])
    kt = np.array([k["f"] for k in keys], float)
    kp = np.array([k["loc"] for k in keys], float) * H
    vp = tangents(kt, kp, [None if k.get("vel") is None else np.array(k["vel"]) * H for k in keys])
    loc = gauss(hermite(kt, kp, vp, frames.astype(float)), float(S.get("smooth", 3.0)))
    if "heading" in S:
        def sched(name):
            ks = sorted(S[name])
            t_ = np.array([k[0] for k in ks], float)
            v_ = np.radians(np.array([[k[1]] for k in ks], float))
            return hermite(t_, v_, tangents(t_, v_, [None] * len(ks)), frames.astype(float))[:, 0]
        heading, pitch = sched("heading"), sched("pitch")
        word_c = np.array([0.0, 0.25 * H, 0.5 * H])
        dist_c = np.linalg.norm(loc - word_c, axis=1)
        fw = np.stack([np.sin(heading) * np.cos(pitch), np.cos(heading) * np.cos(pitch), np.sin(pitch)], 1)
        d = fw * dist_c[:, None]
    else:
        ka = np.array([k["aim"] for k in keys], float) * H
        va = tangents(kt, ka, [None if k.get("aim_vel") is None else np.array(k["aim_vel"]) * H for k in keys])
        aim = gauss(hermite(kt, ka, va, frames.astype(float)), float(S.get("smooth", 3.0)))
        d = aim - loc
        heading = np.unwrap(np.arctan2(d[:, 0], d[:, 1]))
        pitch = np.arctan2(d[:, 2], np.hypot(d[:, 0], d[:, 1]))
    heading = gauss(heading, float(S.get("smooth_ang", 2.0)))
    pitch = gauss(pitch, float(S.get("smooth_ang", 2.0)))
    lens = minjerk_sched(S.get("lens", [[f0, 40.0]]), frames)
    shift = minjerk_sched(S.get("shift_y", [[f0, 0.0]]), frames)
    fl = minjerk_sched(S.get("front_light", [[f0, 1.0]]), frames)
    # optional perceptual ramp: lightness ~ cube root of energy, so energy = ramp**gamma (gamma 3) makes the fronts
    # brighten evenly in L* instead of jumping at the start of the ramp (v5 lit critic: "closer to a switch", 22 Nov 2026)
    fl = np.clip(fl, 0.0, None) ** float(S.get("front_light_gamma", 1.0))
    gl = minjerk_sched(S.get("gold_light", [[f0, 1.0]]), frames)
    zl = minjerk_sched(S.get("graze_light", [[f0, 1.0]]), frames)
    plan = {"name": S.get("name", "p02"), "H": H, "spec": str(pathlib.Path(a.spec).resolve()), "frames": []}
    fwd = np.stack([np.sin(heading) * np.cos(pitch), np.cos(heading) * np.cos(pitch), np.sin(pitch)], 1)
    clear, near = [], []
    for i, f in enumerate(frames):
        c, n = clearance(loc[i], L)
        clear.append(c); near.append(n)
        plan["frames"].append({"f": int(f), "loc": [round(float(x), 5) for x in loc[i]],
                               "quat": [round(x, 8) for x in quat_from(heading[i], pitch[i])],
                               "lens": round(float(lens[i]), 4), "shift_y": round(float(shift[i]), 5),
                               "focus_m": round(float(np.linalg.norm(d[i])), 3),
                               "front_light": round(float(fl[i]), 5),
                               "gold_light": round(float(gl[i]), 5),
                               "graze_light": round(float(zl[i]), 5),
                               "heading_deg": round(math.degrees(heading[i]), 4),
                               "pitch_deg": round(math.degrees(pitch[i]), 4)})
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    # framing: project every letter's front outline (y = 0) through the planned camera
    right = np.stack([np.cos(heading), -np.sin(heading), np.zeros_like(heading)], 1)
    up = np.cross(right, fwd)
    tanh_ = 18.0 / lens                                   # tan(hfov/2), 36 mm sensor, horizontal fit
    tanv_ = tanh_ * 9.0 / 16.0
    frame_stats = []
    for i in range(len(frames)):
        per = {}
        for n in L["names"]:
            pts = np.array([q for poly in L["outlines"][n] for q in poly], float)
            rel = pts - loc[i]
            zf = rel @ fwd[i]
            if np.any(zf <= 0.05):
                per[n] = None
                continue
            xn = (rel @ right[i]) / zf / tanh_[i]
            yn = (rel @ up[i]) / zf / tanv_[i] - 2 * (16.0 / 9.0) * shift[i]
            per[n] = [float(xn.min()), float(xn.max()), float(yn.min()), float(yn.max())]
        full = [n for n, b in per.items() if b and b[0] >= -1 and b[1] <= 1 and b[2] >= -1 and b[3] <= 1]
        bx = [b for b in per.values() if b]
        wb = ([min(b[0] for b in bx), max(b[1] for b in bx), min(b[2] for b in bx), max(b[3] for b in bx)]
              if len(bx) == len(per) else None)
        frame_stats.append({"f": int(frames[i]), "letters_fully_in_frame": full,
                            "word_box_ndc": [round(x, 3) for x in wb] if wb else None,
                            "word_width_frac": round((wb[1] - wb[0]) / 2, 3) if wb else None})
    for r, fs in zip(plan["frames"], frame_stats):
        r["framing"] = fs
    json.dump(plan, open(out / "camera_plan.json", "w"), indent=0)

    # ---------------- statistics (MEASURED on the plan)
    v = np.gradient(loc, axis=0) * FPS
    acc = np.gradient(v, axis=0) * FPS
    jerk = np.gradient(acc, axis=0) * FPS
    sp, ac, jk = (np.linalg.norm(x, axis=1) for x in (v, acc, jerk))
    hr = np.gradient(np.degrees(heading)) * FPS
    pr = np.gradient(np.degrees(pitch)) * FPS
    cosang = np.clip((fwd[1:] * fwd[:-1]).sum(1), -1, 1)
    w = np.degrees(np.arccos(cosang)) * FPS
    w = np.concatenate([[w[0]], 0.5 * (w[1:] + w[:-1]), [w[-1]]])
    wa = np.gradient(w) * FPS
    hra = np.gradient(hr) * FPS
    word_c = np.array([0.0, 0.25 * H, 0.5 * H])
    dist = np.linalg.norm(loc - word_c, axis=1)
    lograte = np.gradient(np.log(dist)) * FPS
    lensrate = np.gradient(np.log(lens)) * FPS
    beats = S.get("beats", [[f0, f1, "all"]])
    st = {"name": plan["name"], "H_m": H, "units": {"speed": "m/s and H/s", "angles": "deg, deg/s, deg/s^2"},
          "beats": []}
    for fa, fb, lab in beats:
        m = (frames >= fa) & (frames <= fb)
        st["beats"].append({
            "beat": lab, "frames": [fa, fb],
            "speed_H_s": [round(float(sp[m].min() / H), 3), round(float(sp[m].max() / H), 3)],
            "accel_max_H_s2": round(float(ac[m].max() / H), 3), "jerk_max_H_s3": round(float(jk[m].max() / H), 3),
            "heading_deg": [round(float(np.degrees(heading[m][0])), 1), round(float(np.degrees(heading[m][-1])), 1)],
            "heading_rate_max_dps": round(float(np.abs(hr[m]).max()), 2),
            "pitch_deg": [round(float(np.degrees(pitch[m]).min()), 1), round(float(np.degrees(pitch[m]).max()), 1)],
            "pitch_rate_max_dps": round(float(np.abs(pr[m]).max()), 2),
            "view_ang_vel_max_dps": round(float(w[m].max()), 2),
            "view_ang_acc_max_dps2": round(float(np.abs(wa[m]).max()), 1),
            "clearance_min_H": round(float(np.min(np.array(clear)[m]) / H), 3),
            "height_H": [round(float(loc[m, 2].min() / H), 3), round(float(loc[m, 2].max() / H), 3)],
            "word_dist_H": [round(float(dist[m][0] / H), 2), round(float(dist[m][-1] / H), 2)],
            "word_dist_lograte_max_per_s": round(float(np.abs(lograte[m]).max()), 3),
            "lens_mm": [round(float(lens[m].min()), 1), round(float(lens[m].max()), 1)],
            "lens_lograte_max_per_s": round(float(np.abs(lensrate[m]).max()), 4)})
    rec = S.get("recognition")
    if rec:
        m = (frames >= rec[0]) & (frames <= rec[1])
        st["recognition_window"] = {"frames": rec, "view_ang_vel_max_dps": round(float(w[m].max()), 2),
                                    "view_ang_acc_max_dps2": round(float(np.abs(wa[m]).max()), 1),
                                    "heading_acc_max_dps2": round(float(np.abs(hra[m]).max()), 1),
                                    "speed_H_s_max": round(float(sp[m].max() / H), 3),
                                    "word_dist_lograte_max_per_s": round(float(np.abs(lograte[m]).max()), 3)}
    allin = [fs["f"] for fs in frame_stats if len(fs["letters_fully_in_frame"]) == len(L["names"])]
    st["framing"] = {"first_frame_all_letters_in_frame": allin[0] if allin else None,
                     "all_in_from_then_on": bool(allin) and allin == list(range(allin[0], f1 + 1)),
                     "word_width_frac_at": {str(f): fs["word_width_frac"] for f, fs in
                                            zip(frames.tolist(), frame_stats) if f in (S.get("recognition") or [f1])[:1] + [f1]},
                     "end_word_box_ndc": frame_stats[-1]["word_box_ndc"]}
    st["totals"] = {"heading_total_turn_deg": round(float(np.abs(np.diff(np.degrees(heading))).sum()), 1),
                    "heading_range_deg": [round(float(np.degrees(heading).min()), 1), round(float(np.degrees(heading).max()), 1)],
                    "path_length_H": round(float(np.linalg.norm(np.diff(loc, axis=0), axis=1).sum() / H), 2),
                    "clearance_min_H": round(float(min(clear) / H), 3),
                    "clearance_min_frame": int(frames[int(np.argmin(clear))]),
                    "nearest_at_min": near[int(np.argmin(clear))],
                    "inside_solid_frames": [int(f) for f, c in zip(frames, clear) if c <= 0.0]}
    json.dump(st, open(out / "camera_stats.json", "w"), indent=1)
    marks = sorted({b[0] for b in beats} | ({rec[0], rec[1]} if rec else set()))
    fl_ = frames.tolist()
    chart(str(out / "motion.png"), [
        ("speed (H/s)", fl_, (sp / H).tolist()),
        ("acceleration (H/s^2)", fl_, (ac / H).tolist()),
        ("heading (deg, from +Y toward +X)", fl_, np.degrees(heading).tolist()),
        ("view angular velocity (deg/s)", fl_, w.tolist()),
        ("view angular acceleration (deg/s^2)", fl_, wa.tolist()),
        ("pitch (deg)", fl_, np.degrees(pitch).tolist()),
        ("height (H)", fl_, (loc[:, 2] / H).tolist()),
        ("clearance to nearest letter (H)", fl_, (np.array(clear) / H).tolist()),
        ("distance to word centre (H, log rate below)", fl_, (dist / H).tolist()),
        ("d ln(distance)/dt (1/s)", fl_, lograte.tolist()),
        ("lens (mm)", fl_, lens.tolist()),
        ("front light factor", fl_, fl.tolist())],
        title=f"Proof 02 camera plan {plan['name']}: MEASURED on the plan (dashed: beat starts, recognition window)",
        marks=marks, row_h=120)
    print(json.dumps(st["totals"]))
    print(json.dumps(st["framing"]))
    for b in st["beats"]:
        print(json.dumps(b))
    if rec:
        print(json.dumps(st["recognition_window"]))


if __name__ == "__main__":
    main()
