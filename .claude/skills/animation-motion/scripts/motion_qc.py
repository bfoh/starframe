#!/usr/bin/env python3
"""Object motion QC from an exported plan (track.json [+ points.npz]).

    python3 motion_qc.py TRACK.json --out OUT_BASE [--objects A,B,C]
        [--points POINTS.npz --min-clearance 0.005 --clearance-until F]
        [--support-z 0.0] [--impact-frames 25,26] [--order A,B,C]
        [--depth-share-max 0.5] [--max-final-error 1e-5]

Targets come from track["extra"]["targets"][name] (16 floats, row-major).
Checks (MEASURED):
  MOT-FINAL-POS / MOT-FINAL-ROT  last frame equals the target pose
  MOT-ACCEL-KICK   no isolated velocity jumps (impact frames exempt)
  MOT-PENETRATION  lowest point never below the support (tol 1 mm)
  MOT-HOVER        never resting above the support (the "hovering symbol")
  MOT-CLEARANCE    pieces never closer than min-clearance before lock-up
  MOT-ORDER        settle order matches the intended order
  MOT-DEPTH-SHARE  share of travel along the camera axis (WARN): moves in
                   depth read as lifts/scale changes, not assembly (STARBOY
                   Formation Proof: Gye Nyame / Dwennimmen "read as lifts")
"""
import argparse
import json
import pathlib
import sys

import numpy as np

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

from starframe import motion as M  # noqa: E402
from starframe import plot  # noqa: E402
from starframe.report import Report  # noqa: E402


def depth_share(track, name, camera_frame="last"):
    """Share of the object's travel along the camera axis. camera_frame="last"
    (default) measures in the LAST frame's camera, so a camera move does not
    count as object motion (v1 used each frame's camera: a dolly-in made even
    static rules score 0.93, measured 20 Nov 2026); "per-frame" = as seen in
    the moving shot."""
    objs = track["objects"]
    cam_name = next((k for k, v in objs.items() if v["type"] == "CAMERA"), None)
    if cam_name is None:
        return None
    C = np.array(objs[cam_name]["matrix"], dtype=float).reshape(-1, 4, 4)
    O = np.array(objs[name]["matrix"], dtype=float).reshape(-1, 4, 4)
    if camera_frame == "last":
        C = np.repeat(C[-1:], len(C), axis=0)
    pc = np.array([np.linalg.inv(c) @ o[:, 3] for c, o in zip(C, O)])[:, :3]
    d = np.diff(pc, axis=0)
    tot = np.sum(np.linalg.norm(d, axis=1))
    if tot < 1e-9:
        return 0.0
    return float(np.sum(np.abs(d[:, 2])) / np.sum(np.abs(d).sum(axis=1)))


def run(track_path, out, objects=None, points=None, min_clear=0.005, clear_until=None, support_z=None,
        impact_frames=(), order=None, depth_max=0.5, max_err=1e-5, do_plot=True):
    tr = M.load_track(track_path)
    targets = (tr.get("extra") or {}).get("targets", {})
    names = objects or [k for k, v in tr["objects"].items() if v["type"] != "CAMERA"]
    rep = Report("Object motion QC", str(track_path))
    series, settle = [], {}
    frames = tr["frames"]
    for n in names:
        om = M.object_metrics(tr, n, target_matrix=targets.get(n), support_z=support_z)
        s = om["summary"]
        if "final_pos_error" in s:
            rep.check(f"MOT-FINAL-POS:{n}", s["final_pos_error"], "<=", max_err, "lock-up must land exactly")
            rep.check(f"MOT-FINAL-ROT:{n}", s["final_rot_error_deg"], "<=", 0.01, "lock-up must land exactly")
        spikes, _ = M.local_spikes(om["accel"])
        spikes = [frames[i] for i in spikes if not any(abs(frames[i] - f) <= 2 for f in impact_frames)]
        rep.check(f"MOT-ACCEL-KICK:{n}", spikes, "empty", None, "velocity jump outside a designed impact")
        if support_z is not None:
            mz = np.array(tr["objects"][n]["min_z"])
            rep.check(f"MOT-PENETRATION:{n}", float(mz.min() - support_z), ">=", -1e-3,
                      "an overshoot must never push a solid through its support")
            rep.check(f"MOT-HOVER:{n}", s.get("hover_frames", []), "empty", None,
                      "resting above the support reads as floating, not placed")
        ds = depth_share(tr, n)
        if ds is not None and om["summary"]["max_speed"] > 1e-6:
            rep.check(f"MOT-DEPTH-SHARE:{n}", round(ds, 3), "<=", depth_max,
                      "travel along the lens axis reads as a lift / scale change", severity="warn")
        settle[n] = s.get("settle_frame")
        series.append((f"{n} speed", frames, om["speed"]))
    if order:
        sf = [settle.get(n) for n in order]
        ok = all(a is not None and b is not None and a <= b for a, b in zip(sf, sf[1:]))
        rep.check("MOT-ORDER", ok, "==", True, f"settle frames {dict(zip(order, sf))} must follow {order}")
    if points:
        # A graze is a pair getting closer IN MOTION than both the threshold
        # and their final (designed) distance. Pairs that already sit closer
        # than the threshold in the final layout are a layout issue (kerning,
        # bevel collision), reported separately as a warning.
        P = np.load(points)
        pf = list(P["frames"])
        lim = len(pf) if clear_until is None else max(1, sum(1 for f in pf if f < clear_until))
        grazes, layout = [], []
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                if a in P.files and b in P.files:
                    c = M.clearance(P[a], P[b])
                    d_final = c[-1]
                    allowed = min(min_clear, d_final) - 1e-6
                    cm = c[:lim]
                    k = int(np.argmin(cm))
                    grazes.append((cm[k] - allowed, cm[k], a, b, pf[k], d_final))
                    if d_final < min_clear:
                        layout.append(f"{a}/{b} {d_final * 1000:.2f} mm")
        if grazes:
            worst = min(grazes)
            rep.check("MOT-CLEARANCE", round(worst[1], 5), ">=", round(min(min_clear, worst[5]), 5),
                      f"closest in motion: {worst[2]}/{worst[3]} at frame {worst[4]} "
                      f"(final distance {worst[5] * 1000:.2f} mm; includes overshoot)")
        rep.check("LAYOUT-CLEARANCE", layout, "empty", None,
                  f"pairs closer than {min_clear * 1000:.1f} mm in the final layout (touching bevels / kerning)",
                  severity="warn")
    rep.note("settle frames (within 1 % of travel): " + json.dumps(settle))
    rep.write(out)
    if do_plot and series:
        plot.chart(out + "_speed.png", series[:6], title=f"Object speeds {pathlib.Path(track_path).name}")
    return rep


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("track")
    ap.add_argument("--out", required=True)
    ap.add_argument("--objects")
    ap.add_argument("--points")
    ap.add_argument("--min-clearance", type=float, default=0.005)
    ap.add_argument("--clearance-until", type=int)
    ap.add_argument("--support-z", type=float)
    ap.add_argument("--impact-frames", default="")
    ap.add_argument("--order")
    ap.add_argument("--depth-share-max", type=float, default=0.5)
    ap.add_argument("--max-final-error", type=float, default=1e-5)
    ap.add_argument("--no-plot", action="store_true")
    a = ap.parse_args()
    r = run(a.track, a.out, a.objects.split(",") if a.objects else None, a.points, a.min_clearance,
            a.clearance_until, a.support_z, [int(x) for x in a.impact_frames.split(",") if x],
            a.order.split(",") if a.order else None, a.depth_share_max, a.max_final_error, not a.no_plot)
    print(("PASS" if r.passed else "FAIL"), a.out + ".md")
    sys.exit(0 if r.passed else 1)
