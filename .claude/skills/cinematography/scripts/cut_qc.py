#!/usr/bin/env python3
"""Connected-cut QC: subject screen position, screen direction / 180-degree
side and camera motion across the cuts of a cut list (system python, numpy).

    python3 cut_qc.py CUTLIST.json --out OUT_BASE [--max-jump 0.10] [--max-vel-diff 0.10]
        [--max-rot-diff 1.0] [--min-subject-speed 0.05]

CUTLIST.json
  {"track": "track.json",             # default track for every shot (path relative to the cut list)
   "subject": "Runner",               # object whose screen position / direction must hold
   "line": [[x0, y0], [x1, y1]],      # optional axis of action (top view); default: the
                                      # subject's travel direction at each cut
   "shots": [{"name": "A", "camera": "CamA", "start": 1, "end": 72},
             {"name": "B", "camera": "CamB", "start": 73, "end": 144, "cut_in": "match"}]}
  A shot may name its own "track". cut_in (every shot after the first):
  "match" (default) | "connected" (the camera move continues through the cut) | "break"
  (a declared change: position jump reported, not failed).

Checks per cut at frame F (the first frame of the incoming shot):
  CUT-POS-JUMP@F    subject screen-centre jump across the cut, in frame widths (y converted
                    to width units) <= max-jump (match / connected)
  CUT-SCREEN-DIR@F  the subject travels the same way across the screen on both sides
                    (sign of its world velocity on each camera's right axis); skipped
                    when the subject is still on either side
  CUT-LINE-SIDE@F   180-degree rule: both cameras on the same side of the axis of action
                    (a camera within 3 degrees of the line is neutral)
  CUT-CAM-VEL@F     connected only: camera velocity vector continuous across the cut,
                    |vB - vA| / max(|vA|, |vB|) <= max-vel-diff; each side is a quadratic
                    through that shot's own last / first 3 frames, evaluated at the cut instant
  CUT-CAM-ROT@F     connected only: view angular-velocity VECTOR continuous (a pan that
                    reverses fails), |wB - wA| <= max(max-rot-diff deg/s, 10 % of the larger)
Per shot
  SHOT-SUBJ-IN-FRAME:NAME  subject centre inside the frame on every frame of the shot,
                           projected through THAT shot's camera
Matching thresholds are PRACTICE NOTES (no sourced numbers): the Director sets them per
film. The subject is projected with each shot's own camera (pinhole, horizontal sensor
fit), so a track exported with camera-switching markers is measured correctly.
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


def cam_at(track, cam, i):
    o = track["objects"][cam]
    M = np.array(o["matrix"][i], float).reshape(4, 4)
    lens = float(o.get("lens", [35.0] * (i + 1))[i])
    sensor = float(o.get("sensor_width", [36.0] * (i + 1))[i])
    return M, lens, sensor


def project(M, lens, sensor, res, p):
    """(x, y, depth) in 0..1 frame units, as world_to_camera_view (horizontal fit)."""
    pc = np.linalg.inv(M) @ np.append(np.asarray(p, float), 1.0)
    z = -pc[2]
    if z <= 1e-9:
        return (float("nan"), float("nan"), float(z))
    w, h = res
    fx = lens / sensor
    return (float(0.5 + fx * pc[0] / z), float(0.5 + fx * (w / h) * pc[1] / z), float(z))


def subject_pos(track, name, i):
    o = track["objects"][name]
    if o.get("center"):
        return np.array(o["center"][i], float)
    return np.array(o["matrix"][i], float).reshape(4, 4)[:3, 3]


def _P(track, cam, k):
    return np.array(track["objects"][cam]["matrix"][k], float).reshape(4, 4)


def _three(track, i, side):
    """Indices of the shot's own last three frames (side -1, ending at i) or
    first three (side +1, starting at i); fewer near the track ends."""
    n = len(track["frames"])
    ks = [i - 2, i - 1, i] if side < 0 else [i, i + 1, i + 2]
    return [k for k in ks if 0 <= k < n]


def cam_vel_at_cut(track, cam, i, side):
    """Camera velocity (m/s) at the cut instant, half a frame beyond frame i,
    from a quadratic through the shot's OWN last / first three frames.
    Both sides of a continuous move then estimate the same instant."""
    fps = float(track["fps"])
    ks = _three(track, i, side)
    P = [_P(track, cam, k)[:3, 3] for k in ks]
    if len(P) < 3:
        return (P[-1] - P[0]) * fps / max(1, len(P) - 1)
    p0, p1, p2 = P
    if side < 0:
        return ((3 * p2 - 4 * p1 + p0) / 2 + 0.5 * (p2 - 2 * p1 + p0)) * fps
    return ((-3 * p0 + 4 * p1 - p2) / 2 - 0.5 * (p0 - 2 * p1 + p2)) * fps


def _omega(fa, fb, fps):
    """Angular-velocity vector (deg/s) taking view direction fa to fb in one frame."""
    ax = np.cross(fa, fb)
    s = np.linalg.norm(ax)
    ang = math.degrees(math.atan2(s, float(np.dot(fa, fb))))
    return ax / s * ang * fps if s > 1e-12 else np.zeros(3)


def view_rate_at_cut(track, cam, i, side):
    """View angular-velocity vector (deg/s) at the cut instant, linearly
    extrapolated from the shot's own two last / first frame-to-frame rates."""
    fps = float(track["fps"])
    ks = _three(track, i, side)
    F = [-_P(track, cam, k)[:3, 2] for k in ks]
    F = [f / np.linalg.norm(f) for f in F]
    if len(F) < 3:
        return _omega(F[0], F[-1], fps) if len(F) > 1 else np.zeros(3)
    w1, w2 = _omega(F[0], F[1], fps), _omega(F[1], F[2], fps)
    return w2 + (w2 - w1) if side < 0 else w1 - (w2 - w1)


def _subj_vel(track, name, i, side):
    fps = float(track["fps"])
    n = len(track["frames"])
    j = i - 1 if side < 0 else i + 1
    if j < 0 or j >= n:
        return np.zeros(3)
    d = subject_pos(track, name, i) - subject_pos(track, name, j)
    return d * fps if side < 0 else -d * fps


def _side(line_p, line_d, cam_xy):
    rel = cam_xy - line_p
    cr = line_d[0] * rel[1] - line_d[1] * rel[0]
    dist = np.linalg.norm(rel)
    if dist < 1e-9 or abs(cr) < math.sin(math.radians(3)) * dist:
        return 0
    return 1 if cr > 0 else -1


def run(cutlist, out, max_jump=0.10, max_vel_diff=0.10, max_rot_diff=1.0, min_subject_speed=0.05):
    cl_path = pathlib.Path(cutlist)
    cl = json.loads(cl_path.read_text())
    cache = {}

    def load(p):
        p = pathlib.Path(p)
        p = p if p.is_absolute() else cl_path.parent / p
        if str(p) not in cache:
            cache[str(p)] = json.loads(p.read_text())
        return cache[str(p)]
    subj = cl["subject"]
    shots = cl["shots"]
    rep = Report("Connected-cut QC", str(cutlist))
    metrics = {"cuts": [], "shots": []}
    for sh in shots:
        tr = load(sh.get("track", cl.get("track", "track.json")))
        fr = tr["frames"]
        idx = [fr.index(f) for f in range(sh["start"], sh["end"] + 1) if f in fr]
        res = tr["resolution"]
        out_frames = []
        for i in idx:
            M, lens, sensor = cam_at(tr, sh["camera"], i)
            x, y, z = project(M, lens, sensor, res, subject_pos(tr, subj, i))
            if not (z > 0 and 0 <= x <= 1 and 0 <= y <= 1):
                out_frames.append(fr[i])
        rep.check(f"SHOT-SUBJ-IN-FRAME:{sh['name']}", out_frames, "empty", None,
                  f"{subj} centre must stay in frame through shot {sh['name']} (its own camera)")
        metrics["shots"].append({"name": sh["name"], "frames_outside": out_frames})
    for a, b in zip(shots, shots[1:]):
        kind = b.get("cut_in", "match")
        ta = load(a.get("track", cl.get("track", "track.json")))
        tb = load(b.get("track", cl.get("track", "track.json")))
        ia, ib = ta["frames"].index(a["end"]), tb["frames"].index(b["start"])
        F = b["start"]
        Ma, la, sa = cam_at(ta, a["camera"], ia)
        Mb, lb, sb = cam_at(tb, b["camera"], ib)
        pa = project(Ma, la, sa, ta["resolution"], subject_pos(ta, subj, ia))
        pb = project(Mb, lb, sb, tb["resolution"], subject_pos(tb, subj, ib))
        w, h = ta["resolution"]
        jump = float(math.hypot(pb[0] - pa[0], (pb[1] - pa[1]) * h / w))
        rec = {"frame": F, "kind": kind, "from": a["name"], "to": b["name"], "screen_a": pa[:2], "screen_b": pb[:2],
               "pos_jump_w": jump}
        if kind == "break":
            rep.note(f"cut @{F} declared 'break': subject screen jump {jump:.3f} W (not checked)")
        else:
            rep.check(f"CUT-POS-JUMP@{F}", jump, "<=", max_jump,
                      "match cut: the eye lands where the subject was (practice threshold, frame widths)")
        va, vb = _subj_vel(ta, subj, ia, -1), _subj_vel(tb, subj, ib, +1)
        sp_a, sp_b = float(np.linalg.norm(va[:2])), float(np.linalg.norm(vb[:2]))
        da = float(np.dot(va, Ma[:3, 0])) if sp_a >= min_subject_speed else None
        db = float(np.dot(vb, Mb[:3, 0])) if sp_b >= min_subject_speed else None
        rec.update(subject_speed_a=sp_a, subject_speed_b=sp_b, screen_dir_a=da, screen_dir_b=db)
        if da is not None and db is not None:
            same = (da > 0) == (db > 0)
            rep.check(f"CUT-SCREEN-DIR@{F}", 1 if same else 0, "==", 1,
                      f"subject travels {'right' if da > 0 else 'left'} on screen before the cut and "
                      f"{'right' if db > 0 else 'left'} after (a reversal reads as crossing the line)")
        else:
            rep.note(f"cut @{F}: subject still on one side (speed {sp_a:.3f} / {sp_b:.3f} m/s): "
                     "screen direction not checked")
        if cl.get("line"):
            p0 = np.array(cl["line"][0], float)
            d = np.array(cl["line"][1], float) - p0
            src = "declared line"
        elif sp_a >= min_subject_speed:
            p0 = subject_pos(ta, subj, ia)[:2]
            d = va[:2]
            src = "subject travel direction"
        else:
            p0 = d = None
            src = None
        if d is not None:
            d = d / np.linalg.norm(d)
            s_a, s_b = _side(p0, d, Ma[:3, 3][:2]), _side(p0, d, Mb[:3, 3][:2])
            ok = 1 if (s_a == 0 or s_b == 0 or s_a == s_b) else 0
            rec.update(side_a=s_a, side_b=s_b, line_source=src)
            rep.check(f"CUT-LINE-SIDE@{F}", ok, "==", 1,
                      f"180-degree rule against the {src}: camera sides {s_a:+d} / {s_b:+d} (0 = on the line)")
        else:
            rep.note(f"cut @{F}: no axis of action (still subject, no 'line'): 180-degree side not checked")
        if kind == "connected":
            ca, cb = cam_vel_at_cut(ta, a["camera"], ia, -1), cam_vel_at_cut(tb, b["camera"], ib, +1)
            big = max(np.linalg.norm(ca), np.linalg.norm(cb))
            dv = float(np.linalg.norm(cb - ca) / big) if big > 1e-6 else 0.0
            wa, wb = view_rate_at_cut(ta, a["camera"], ia, -1), view_rate_at_cut(tb, b["camera"], ib, +1)
            na, nb = float(np.linalg.norm(wa)), float(np.linalg.norm(wb))
            dw = float(np.linalg.norm(wb - wa))
            rec.update(cam_vel_a=ca.tolist(), cam_vel_b=cb.tolist(), cam_vel_rel_diff=dv, view_rate_a=na,
                       view_rate_b=nb, view_rate_diff=dw)
            rep.check(f"CUT-CAM-VEL@{F}", dv, "<=", max_vel_diff,
                      f"connected cut: camera {np.linalg.norm(ca):.3f} -> {np.linalg.norm(cb):.3f} m/s at the cut "
                      "instant (each side extrapolated from its own frames) must continue: no velocity kick")
            rep.check(f"CUT-CAM-ROT@{F}", dw, "<=", max(max_rot_diff, 0.1 * max(na, nb)),
                      f"connected cut: view rotation {na:.2f} -> {nb:.2f} deg/s (vectors) must continue")
        metrics["cuts"].append(rec)
    rep.note("matching thresholds are practice notes (unsourced); a passing cut is not an approved cut")
    rep.write(out)
    with open(out + "_metrics.json", "w") as fh:
        json.dump(metrics, fh, indent=1)
    return rep


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cutlist")
    ap.add_argument("--out", required=True)
    ap.add_argument("--max-jump", type=float, default=0.10)
    ap.add_argument("--max-vel-diff", type=float, default=0.10)
    ap.add_argument("--max-rot-diff", type=float, default=1.0)
    ap.add_argument("--min-subject-speed", type=float, default=0.05)
    a = ap.parse_args()
    r = run(a.cutlist, a.out, a.max_jump, a.max_vel_diff, a.max_rot_diff, a.min_subject_speed)
    print(("PASS" if r.passed else "FAIL"), a.out + ".md")
    sys.exit(0 if r.passed else 1)
