#!/usr/bin/env python3
"""Letter-arrival QC: does each letter arrive from depth, decelerate, seat on
its baseline and resolve into the lock-up? (pure numpy; reads track.json)

    python3 letter_qc.py TRACK.json --out OUT_BASE [--camera Camera]

Needs track["extra"]:
  targets  {name: 16 floats row-major}  final (lock-up) matrix of each letter
  letters  {name: {"word": W, "f0": start, "f1": planned lock frame}}
  words    {W: [names in reading order]}
  height_m logo height in metres (tolerances scale with it)

Object travel is measured in the LOCK-UP camera (the camera's last frame), so
camera moves do not count as letter motion. Checks (MEASURED; worst letter
reported, every letter in OUT.json):
  LA-LOCK-ON-TIME     position error at the planned lock frame <= 0.05 % H
  LA-NO-DRIFT         nothing moves after its lock frame (<= 1e-5 m)
  LA-OVERSHOOT        never passes its seat along the final approach (<= 0.02 % H)
  LA-SEAT-DIRECTION   the LANDING (last 25 % of the planned travel time, the
                      braking the viewer sees) comes down onto the baseline:
                      angle from straight down <= 35 deg
  LA-LANDING-DEPTH    no camera-axis travel during the landing (<= 0.2 % H):
                      a letter still approaching the lens while it seats
                      grows in scale and reads as a zoom, not a set-down
  LA-BASELINE-DIP     lowest point never below its seated lowest point (<= 0.02 % H),
                      as SEEN in the shot: the letter's bottom vs its seated bottom,
                      both through the render camera of that frame (a letter far back
                      on a camera ray is lower in world z but above its baseline)
  LA-EMERGE           frames from 10 % to 90 % visible >= 6 (practice value). Visibility =
                      extra["visibility"] (per-letter light-up) or the depth gate's
                      transmittance. v3/v4 crossed the gate at peak speed: 0-1 frames, a pop
  LA-SLIDE (warn)     largest screen offset from the seat while visible, render camera,
                      <= 0.02 frame widths. v3 0.15-0.24, v4 0.045-0.054 (camera still
                      settling); critics read both as a slide
  LA-DECEL-SHARE      share of the travel time after peak speed >= 0.55
                      ("decelerates convincingly": most of the move is braking)
  LA-SCREEN-TRAVEL    VISIBLE screen-plane travel >= 0.08 frame widths (WARN
                      below): a move mostly along the view axis reads as a scale
                      fade (HOME MADE audit Q1: "are the letters still 3D?")
  LA-VISIBLE-GROWTH   apparent growth while VISIBLE (first frame the depth gate
                      lets >= 50 % through, to the lock): camera distance at
                      first sight / at lock - 1 >= 0.15 (practice value). v2 of
                      the HOME MADE benchmark measured 0.04-0.06: the depth move
                      happened behind the gate and a zero-context critic saw "a
                      sideways type-on" (20 Nov 2026). Visible = transmittance
                      through extra["depth_gate"] >= 0.5 and inside the frame
  LA-PEAK-SCREEN-SPEED  <= 0.05 frame widths per frame (practice note,
                      unsourced: faster than ~20 frames per frame-width cannot be
                      read at 24 fps; calibrated on the HOME MADE strip finding)
  LA-ORDER            measured lock frames follow reading order in each word
  LA-HOLD             the whole frame (letters + camera) holds still >= 1.5 s
  LA-PREROLL          before its start frame no letter is visible: either
                      outside the frame or behind the depth gate at <= 2 %
                      transmittance (extra["depth_gate"] = {density, y_near});
                      v1 of the HOME MADE benchmark showed letters waiting as
                      grey ghosts at 16-39 % (observed 20 Nov 2026)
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
from starframe.report import Report  # noqa: E402
from starframe.testing import project  # noqa: E402


def _M(rec):
    return np.array(rec["matrix"], float).reshape(-1, 4, 4)


def measure(tr, cam_name=None):
    ex = tr.get("extra") or {}
    H = float(ex.get("height_m", 1.0))
    objs = tr["objects"]
    frames = tr["frames"]
    fps = float(tr["fps"])
    cam_name = cam_name or next((k for k, v in objs.items() if v["type"] == "CAMERA"), None)
    C = _M(objs[cam_name]) if cam_name else None
    lens = objs[cam_name]["lens"][-1] if cam_name else 50.0
    sensor = objs[cam_name]["sensor_width"][-1] if cam_name else 36.0
    res = tr["resolution"]
    out = {}
    for name, meta in ex["letters"].items():
        P = _M(objs[name])[:, :3, 3]
        T = np.array(ex["targets"][name], float).reshape(4, 4)[:3, 3]
        minz = np.array(objs[name]["min_z"], float)
        f0, f1 = int(meta["f0"]), int(meta["f1"])
        i0, i1 = frames.index(max(f0, frames[0])), frames.index(min(f1, frames[-1]))
        err = np.linalg.norm(P - T, axis=1)
        # measured lock frame: first frame after which error stays <= 1e-5
        stay = np.where(err > 1e-5)[0]
        lock_idx = int(stay[-1] + 1) if len(stay) else 0
        seg = P[i0:i1 + 1]
        steps = np.linalg.norm(np.diff(seg, axis=0), axis=1)
        L = float(steps.sum())
        # landing = last 25 % of the planned travel time
        kl = i0 + int(round(0.75 * (i1 - i0)))
        app = T - P[kl]
        n = np.linalg.norm(app)
        seat_angle = float(np.degrees(np.arccos(np.clip(-app[2] / n, -1, 1)))) if n > 1e-9 else 0.0
        # overshoot along the last approach direction (unit vector toward the seat)
        last_dir = app / n if n > 1e-9 else np.zeros(3)
        # final approach only, as documented (v1-v3 measured from f0: a start below the baseline
        # far back on a camera ray, hidden by the gate, counted as an "overshoot")
        over = float(np.max((P[kl:] - T) @ last_dir)) if n > 1e-9 else 0.0
        if C is not None:          # camera-axis distance in the lock-up camera during the landing
            Ci = np.linalg.inv(C[-1])
            zc = np.array([(Ci @ np.append(p, 1.0))[2] for p in P[kl:i1 + 1]])
            landing_depth = float(np.abs(zc - zc[-1]).max())
        else:
            landing_depth = 0.0
        if C is not None:   # as SEEN in the shot: letter bottom vs its seated bottom, same camera
            zoff = minz[-1] - P[-1][2]
            dips = []
            for k in range(len(P)):
                qa = project(C[k], (P[k][0], P[k][1], minz[k]), lens, sensor, res)
                qs = project(C[k], (T[0], T[1], T[2] + zoff), lens, sensor, res)
                pf = np.linalg.inv(C[k]) @ np.append(T, 1.0)
                per_unit = -pf[2] / ((lens / sensor) * (res[0] / res[1]))
                dips.append((qa[1] - qs[1]) * per_unit)
            dip = float(min(dips))
        else:
            dip = float(np.min(minz - minz[-1]))
        # deceleration share
        sp = np.r_[0.0, steps] * fps
        pk = int(np.argmax(sp)) if len(sp) else 0
        decel = float((len(seg) - 1 - pk) / max(1, len(seg) - 1))
        # screen travel in the lock-up camera
        if C is not None:
            S = np.array([project(C[-1], p, lens, sensor, res)[:2] for p in P], float)
            S[:, 1] *= res[1] / res[0]                      # both axes in frame widths
            ds = np.linalg.norm(np.diff(S, axis=0), axis=1)
            scr, peak = float(ds[i0:i1].sum()), float(ds.max()) if len(ds) else 0.0
        else:
            scr = peak = None
        gate = ex.get("depth_gate")
        vis_ex = (ex.get("visibility") or {}).get(name)
        if vis_ex is not None:          # per-letter light-up exported by the demo
            trans = [float(v) for v in vis_ex]
        else:
            trans = [1.0 if not gate else math.exp(-gate["density"] * max(0.0, p[1] - gate["y_near"])) for p in P]
        kv = next((k for k in range(i0, len(P)) if trans[k] >= 0.5), i1)
        k10 = next((k for k in range(len(P)) if trans[k] >= 0.1), None)
        k90 = next((k for k in range(len(P)) if trans[k] >= 0.9), None)
        emerge = (k90 - k10) if (k10 is not None and k90 is not None) else None
        # slide: screen offset from the seat, in the SAME (render) camera, while visible
        if C is not None:
            sl = []
            for k in range(kv, len(P)):
                qa, qs = project(C[k], P[k], lens, sensor, res), project(C[k], T, lens, sensor, res)
                sl.append(float(np.hypot(qa[0] - qs[0], (qa[1] - qs[1]) * res[1] / res[0])))
            slide = max(sl) if sl else 0.0
        else:
            slide = None
        if C is not None:
            dist = lambda k: float(np.linalg.norm(P[k] - C[k][:3, 3]))  # noqa: E731
            growth = dist(kv) / dist(i1) - 1.0
            scr = float(ds[kv:i1].sum()) if kv < i1 else 0.0       # visible screen travel only
        else:
            growth = None
        pre = 0.0
        for k in range(0, i0 + 1):
            if C is not None:
                sx, sy, sz = project(C[k], P[k], lens, sensor, res)
                if sz <= 0 or not (-0.05 <= sx <= 1.05 and -0.05 <= sy <= 1.05):
                    continue
            pre = max(pre, trans[k])
        out[name] = {"visible_growth": growth, "first_visible": frames[kv], "emerge_frames": emerge, "slide": slide, "preroll_visibility": pre, "word": meta["word"], "f0": f0, "f1": f1, "lock_measured": frames[lock_idx],
                     "err_at_f1": float(err[i1]), "drift_after_f1": float(err[i1:].max()),
                     "overshoot": over, "seat_angle_deg": seat_angle, "landing_depth": landing_depth, "baseline_dip": dip,
                     "decel_share": decel, "screen_travel": scr, "peak_screen_speed": peak, "path_len": L}
    # hold: last frame where anything (incl. camera) moves
    moving = 0
    for name, rec in objs.items():
        A = _M(rec)
        d = np.abs(np.diff(A, axis=0)).reshape(len(A) - 1, -1).max(axis=1)
        idx = np.where(d > 1e-7)[0]
        if len(idx):
            moving = max(moving, int(idx[-1]) + 1)
    hold_s = (len(frames) - 1 - moving) / fps
    return out, hold_s, H


def run(track_path, out, cam=None):
    tr = json.load(open(track_path))
    m, hold_s, H = measure(tr, cam)
    ex = tr["extra"]
    rep = Report("Letter arrival QC", str(track_path))

    def worst(key, fn=max):
        n = fn(m, key=lambda k: m[k][key])
        return n, m[n][key]
    n, v = worst("err_at_f1")
    rep.check("LA-LOCK-ON-TIME", round(v, 7), "<=", 0.0005 * H, f"seated by its planned lock frame (worst {n})")
    n, v = worst("drift_after_f1")
    rep.check("LA-NO-DRIFT", round(v, 7), "<=", 1e-5, f"no motion after lock (worst {n})")
    n, v = worst("overshoot")
    rep.check("LA-OVERSHOOT", round(v, 6), "<=", 0.0002 * H,
              f"never passes the seat: kerning gaps are millimetres (worst {n})")
    n, v = worst("seat_angle_deg")
    rep.check("LA-SEAT-DIRECTION", round(v, 2), "<=", 35.0, f"sets down onto the baseline (worst {n})")
    n, v = worst("landing_depth")
    rep.check("LA-LANDING-DEPTH", round(v, 6), "<=", 0.002 * H, f"no zoom while seating (worst {n})")
    n, v = worst("baseline_dip", min)
    rep.check("LA-BASELINE-DIP", round(v, 6), ">=", -0.0002 * H, f"never sinks below its seat (worst {n})")
    n, v = worst("decel_share", min)
    rep.check("LA-DECEL-SHARE", round(v, 3), ">=", 0.55, f"most of the move is braking (worst {n})")
    if all(x["screen_travel"] is not None for x in m.values()):
        n, v = worst("screen_travel", min)
        rep.check("LA-SCREEN-TRAVEL", round(v, 4), ">=", 0.08,
                  f"visible travel in the frame, not a depth fade (worst {n})", severity="warn")
        n, v = worst("peak_screen_speed")
        rep.check("LA-PEAK-SCREEN-SPEED", round(v, 4), "<=", 0.05, f"readable at 24 fps (worst {n})")
    bad_order = []
    for w, names in ex["words"].items():
        lk = [m[k]["lock_measured"] for k in names if k in m]
        if any(b < a for a, b in zip(lk, lk[1:])):
            bad_order.append(w)
    rep.check("LA-ORDER", bad_order, "empty", None, "letters seat in reading order")
    if all(x["visible_growth"] is not None for x in m.values()):
        n, v = worst("visible_growth", min)
        rep.check("LA-VISIBLE-GROWTH", round(v, 4), ">=", 0.15,
                  f"the approach in depth is SEEN, not hidden behind the gate (worst {n}; practice value)")
    if all(x["emerge_frames"] is not None for x in m.values()) and (ex.get("visibility") or ex.get("depth_gate")):
        n, v = worst("emerge_frames", min)
        rep.check("LA-EMERGE", v, ">=", 6, f"frames from 10 % to 90 % visible: comes out of darkness, does not pop "
                  f"(worst {n}; practice value, v3/v4 0-1 frames)")
    if all(x["slide"] is not None for x in m.values()):
        n, v = worst("slide")
        rep.check("LA-SLIDE", round(v, 4), "<=", 0.02, f"largest screen offset from its seat while visible, render "
                  f"camera, frame widths (worst {n}); warn: a sideways arrival can be a design choice", severity="warn")
    n, v = worst("preroll_visibility")
    rep.check("LA-PREROLL", round(v, 4), "<=", 0.02, f"no letter waits visibly before it moves (worst {n})")
    rep.check("LA-HOLD", round(hold_s, 3), ">=", 1.5, "the resolved logo holds still long enough to read")
    rep.note("Per letter (name: lock planned/measured, decel share, screen travel, seat angle): " + "; ".join(
        f"{k}: {v['f1']}/{v['lock_measured']}, {v['decel_share']:.2f}, "
        f"{(v['screen_travel'] or 0):.3f}, {v['seat_angle_deg']:.1f}" for k, v in m.items()))
    rep.write(out)
    with open(out + "_letters.json", "w") as f:
        json.dump({"letters": m, "hold_s": hold_s}, f, indent=1)
    return rep


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("track")
    ap.add_argument("--out", required=True)
    ap.add_argument("--camera", default=None)
    a = ap.parse_args()
    r = run(a.track, a.out, a.camera)
    print("PASS" if r.passed else "FAIL", a.out)
    sys.exit(0 if r.passed else 1)
